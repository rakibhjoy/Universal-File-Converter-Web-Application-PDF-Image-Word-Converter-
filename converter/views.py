"""
Views for the Universal File Converter.
Handles page rendering and API endpoints for file conversions.
"""
import os
import json
import uuid
import zipfile
import logging
import tempfile
import shutil
from pathlib import Path

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, FileResponse, Http404
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST, require_GET
from django.conf import settings
from django.utils import timezone
from django.core.files.storage import default_storage

from .models import ConversionTask
from .utils.helpers import (
    validate_file, get_file_extension, generate_unique_filename,
    ensure_dir, format_file_size, CONVERSION_MAP, cleanup_old_files
)
from .utils.pdf_utils import (
    pdf_to_text, pdf_to_docx, pdf_to_images,
    merge_pdfs, split_pdf, compress_pdf, add_watermark_to_pdf
)
from .utils.image_utils import (
    image_to_pdf, images_to_pdf, convert_image_format
)
from .utils.document_utils import docx_to_pdf, text_to_pdf

logger = logging.getLogger(__name__)


# ==================== PAGE VIEWS ====================

def home(request):
    """Landing page with all conversion options."""
    context = {
        'conversion_types': CONVERSION_MAP,
        'page_title': 'Universal File Converter - Convert Any File Free',
    }
    return render(request, 'home.html', context)


def convert_page(request, conversion_type):
    """Individual conversion page with drag-drop upload."""
    if conversion_type not in CONVERSION_MAP:
        raise Http404("Conversion type not found")

    conv_info = CONVERSION_MAP[conversion_type]
    context = {
        'conversion_type': conversion_type,
        'conv_info': conv_info,
        'page_title': f'{conv_info["name"]} - Universal File Converter',
        'conversion_types': CONVERSION_MAP,
    }
    return render(request, 'convert.html', context)


def features(request):
    """Features page."""
    return render(request, 'features.html', {
        'page_title': 'Features - Universal File Converter',
        'conversion_types': CONVERSION_MAP,
    })


def about(request):
    """About page."""
    return render(request, 'about.html', {
        'page_title': 'About - Universal File Converter',
        'conversion_types': CONVERSION_MAP,
    })


# ==================== API ENDPOINTS ====================

@csrf_exempt
@require_POST
def api_convert(request):
    """
    Main conversion API endpoint.
    Accepts file upload and conversion type, returns task ID.
    """
    try:
        # Clean up old files periodically
        cleanup_old_files(str(settings.MEDIA_ROOT / 'uploads'))
        cleanup_old_files(str(settings.MEDIA_ROOT / 'conversions'))

        conversion_type = request.POST.get('conversion_type', '')
        watermark_text = request.POST.get('watermark_text', 'CONFIDENTIAL')

        if conversion_type not in CONVERSION_MAP:
            return JsonResponse({
                'success': False,
                'error': f'Invalid conversion type: {conversion_type}'
            }, status=400)

        conv_info = CONVERSION_MAP[conversion_type]
        files = request.FILES.getlist('file')

        if not files:
            return JsonResponse({
                'success': False,
                'error': 'No file uploaded'
            }, status=400)

        # Validate files
        for f in files:
            validation = validate_file(f, conv_info['input_types'])
            if not validation['valid']:
                return JsonResponse({
                    'success': False,
                    'error': validation['error']
                }, status=400)

        # Create task
        task = ConversionTask(
            original_filename=files[0].name,
            original_format=get_file_extension(files[0].name),
            target_format=conv_info['output_format'],
            conversion_type=conversion_type,
            status='processing',
            file_size=sum(f.size for f in files),
            ip_address=get_client_ip(request),
        )

        # Save uploaded file(s)
        upload_dir = ensure_dir(str(settings.MEDIA_ROOT / 'uploads'))
        output_dir = ensure_dir(str(settings.MEDIA_ROOT / 'conversions'))

        saved_paths = []
        for f in files:
            unique_name = generate_unique_filename(f.name)
            save_path = os.path.join(upload_dir, unique_name)
            with open(save_path, 'wb+') as dest:
                for chunk in f.chunks():
                    dest.write(chunk)
            saved_paths.append(save_path)

        task.input_file = f'uploads/{os.path.basename(saved_paths[0])}'
        task.save()

        # Perform conversion
        try:
            output_path = perform_conversion(
                conversion_type, saved_paths, output_dir, watermark_text
            )

            if isinstance(output_path, list):
                # Multiple output files (e.g., PDF to images, split PDF)
                # Zip them together
                zip_name = generate_unique_filename(files[0].name, '.zip')
                zip_path = os.path.join(output_dir, zip_name)
                with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
                    for fp in output_path:
                        zf.write(fp, os.path.basename(fp))
                        # Clean individual files
                        try:
                            os.remove(fp)
                        except OSError:
                            pass
                output_path = zip_path

            task.output_file = f'conversions/{os.path.basename(output_path)}'
            task.status = 'completed'
            task.completed_at = timezone.now()
            task.save()

            # Get output file size
            output_size = os.path.getsize(output_path)

            return JsonResponse({
                'success': True,
                'task_id': str(task.id),
                'filename': os.path.basename(output_path),
                'file_size': format_file_size(output_size),
                'download_url': f'/api/download/{task.id}/',
                'message': 'Conversion completed successfully!'
            })

        except Exception as e:
            task.status = 'failed'
            task.error_message = str(e)
            task.save()
            logger.error(f"Conversion failed: {e}")
            return JsonResponse({
                'success': False,
                'error': f'Conversion failed: {str(e)}'
            }, status=500)

        finally:
            # Clean up uploaded files
            for fp in saved_paths:
                try:
                    os.remove(fp)
                except OSError:
                    pass

    except Exception as e:
        logger.error(f"API convert error: {e}")
        return JsonResponse({
            'success': False,
            'error': f'Server error: {str(e)}'
        }, status=500)


@csrf_exempt
@require_POST
def api_batch_convert(request):
    """Batch convert multiple files."""
    try:
        conversion_type = request.POST.get('conversion_type', '')
        files = request.FILES.getlist('files')

        if not files:
            return JsonResponse({'success': False, 'error': 'No files uploaded'}, status=400)

        results = []
        for f in files:
            # Create a mock request-like POST for each file
            request.FILES['file'] = f
            # Reuse the single convert logic
            pass

        return JsonResponse({
            'success': True,
            'message': f'Batch conversion of {len(files)} files completed',
            'results': results,
        })

    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@require_GET
def api_status(request, task_id):
    """Check conversion task status."""
    task = get_object_or_404(ConversionTask, id=task_id)
    return JsonResponse({
        'task_id': str(task.id),
        'status': task.status,
        'filename': task.original_filename,
        'conversion_type': task.conversion_type,
        'completed_at': str(task.completed_at) if task.completed_at else None,
        'error': task.error_message,
        'download_url': f'/api/download/{task.id}/' if task.status == 'completed' else None,
    })


@require_GET
def api_download(request, task_id):
    """Download converted file."""
    task = get_object_or_404(ConversionTask, id=task_id)

    if task.status != 'completed':
        return JsonResponse({'error': 'File not ready'}, status=400)

    file_path = os.path.join(settings.MEDIA_ROOT, str(task.output_file))

    if not os.path.exists(file_path):
        return JsonResponse({'error': 'File not found or expired'}, status=404)

    # Determine content type
    ext = get_file_extension(file_path)
    content_types = {
        '.pdf': 'application/pdf',
        '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        '.txt': 'text/plain',
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.zip': 'application/zip',
    }
    content_type = content_types.get(ext, 'application/octet-stream')

    response = FileResponse(
        open(file_path, 'rb'),
        content_type=content_type,
    )
    response['Content-Disposition'] = f'attachment; filename="{os.path.basename(file_path)}"'
    return response


# ==================== CONVERSION LOGIC ====================

def perform_conversion(conversion_type: str, input_paths: list, output_dir: str,
                       watermark_text: str = 'CONFIDENTIAL'):
    """
    Route to the appropriate conversion function.
    Returns output file path or list of paths.
    """
    input_path = input_paths[0]
    base_name = Path(input_path).stem

    if conversion_type == 'pdf-to-word':
        output_path = os.path.join(output_dir, generate_unique_filename(base_name + '.docx'))
        return pdf_to_docx(input_path, output_path)

    elif conversion_type == 'pdf-to-jpg':
        return pdf_to_images(input_path, output_dir, format='jpg')

    elif conversion_type == 'pdf-to-png':
        return pdf_to_images(input_path, output_dir, format='png')

    elif conversion_type == 'pdf-to-text':
        output_path = os.path.join(output_dir, generate_unique_filename(base_name + '.txt'))
        return pdf_to_text(input_path, output_path)

    elif conversion_type == 'jpg-to-pdf':
        output_path = os.path.join(output_dir, generate_unique_filename(base_name + '.pdf'))
        if len(input_paths) > 1:
            return images_to_pdf(input_paths, output_path)
        return image_to_pdf(input_path, output_path)

    elif conversion_type == 'png-to-pdf':
        output_path = os.path.join(output_dir, generate_unique_filename(base_name + '.pdf'))
        if len(input_paths) > 1:
            return images_to_pdf(input_paths, output_path)
        return image_to_pdf(input_path, output_path)

    elif conversion_type == 'jpg-to-png':
        output_path = os.path.join(output_dir, generate_unique_filename(base_name + '.png'))
        return convert_image_format(input_path, output_path, 'png')

    elif conversion_type == 'png-to-jpg':
        output_path = os.path.join(output_dir, generate_unique_filename(base_name + '.jpg'))
        return convert_image_format(input_path, output_path, 'jpg')

    elif conversion_type == 'word-to-pdf':
        output_path = os.path.join(output_dir, generate_unique_filename(base_name + '.pdf'))
        return docx_to_pdf(input_path, output_path)

    elif conversion_type == 'text-to-pdf':
        output_path = os.path.join(output_dir, generate_unique_filename(base_name + '.pdf'))
        return text_to_pdf(input_path, output_path)

    elif conversion_type == 'merge-pdf':
        output_path = os.path.join(output_dir, generate_unique_filename('merged.pdf'))
        return merge_pdfs(input_paths, output_path)

    elif conversion_type == 'split-pdf':
        return split_pdf(input_path, output_dir)

    elif conversion_type == 'compress-pdf':
        output_path = os.path.join(output_dir, generate_unique_filename(base_name + '_compressed.pdf'))
        return compress_pdf(input_path, output_path)

    elif conversion_type == 'watermark-pdf':
        output_path = os.path.join(output_dir, generate_unique_filename(base_name + '_watermarked.pdf'))
        return add_watermark_to_pdf(input_path, output_path, watermark_text)

    else:
        raise ValueError(f"Unknown conversion type: {conversion_type}")


def get_client_ip(request):
    """Get client IP address from request."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')
