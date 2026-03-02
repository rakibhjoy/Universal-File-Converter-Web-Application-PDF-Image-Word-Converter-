"""
File validation and helper utilities.
Handles file type validation, size checks, and cleanup.
"""
import os
import time
import logging
import hashlib
from pathlib import Path
from django.conf import settings

logger = logging.getLogger(__name__)

# Allowed MIME types for security
ALLOWED_MIME_TYPES = {
    'application/pdf': '.pdf',
    'image/jpeg': '.jpg',
    'image/png': '.png',
    'image/bmp': '.bmp',
    'image/gif': '.gif',
    'image/tiff': '.tiff',
    'image/webp': '.webp',
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document': '.docx',
    'text/plain': '.txt',
    'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': '.xlsx',
}


def validate_file(file_obj, allowed_types=None) -> dict:
    """
    Validate uploaded file for type and size.
    Returns dict with 'valid' bool and 'error' message.
    """
    result = {'valid': True, 'error': ''}

    # Check file size
    if file_obj.size > settings.MAX_UPLOAD_SIZE:
        max_mb = settings.MAX_UPLOAD_SIZE / (1024 * 1024)
        result['valid'] = False
        result['error'] = f'File size exceeds maximum limit of {max_mb:.0f}MB'
        return result

    # Check file size is not zero
    if file_obj.size == 0:
        result['valid'] = False
        result['error'] = 'File is empty'
        return result

    # Get file extension
    ext = Path(file_obj.name).suffix.lower()

    # Validate extension
    if allowed_types:
        all_extensions = []
        for type_key in allowed_types:
            if type_key in settings.ALLOWED_EXTENSIONS:
                all_extensions.extend(settings.ALLOWED_EXTENSIONS[type_key])
        if ext not in all_extensions:
            result['valid'] = False
            result['error'] = f'File type "{ext}" is not allowed. Allowed: {", ".join(all_extensions)}'
            return result

    return result


def get_file_extension(filename: str) -> str:
    """Get lowercase file extension."""
    return Path(filename).suffix.lower()


def generate_unique_filename(original_name: str, suffix: str = '') -> str:
    """Generate a unique filename using hash."""
    name = Path(original_name).stem
    timestamp = str(time.time())
    hash_str = hashlib.md5(f"{name}{timestamp}".encode()).hexdigest()[:8]
    ext = suffix if suffix else Path(original_name).suffix
    return f"{name}_{hash_str}{ext}"


def ensure_dir(dir_path: str) -> str:
    """Ensure directory exists, create if not."""
    os.makedirs(dir_path, exist_ok=True)
    return dir_path


def cleanup_old_files(directory: str, max_age_seconds: int = None):
    """Delete files older than max_age_seconds."""
    if max_age_seconds is None:
        max_age_seconds = settings.FILE_EXPIRY_TIME

    if not os.path.exists(directory):
        return

    current_time = time.time()
    for root, dirs, files in os.walk(directory):
        for filename in files:
            filepath = os.path.join(root, filename)
            try:
                file_age = current_time - os.path.getmtime(filepath)
                if file_age > max_age_seconds:
                    os.remove(filepath)
                    logger.info(f"Cleaned up expired file: {filepath}")
            except OSError as e:
                logger.warning(f"Could not delete {filepath}: {e}")


def get_file_info(file_obj) -> dict:
    """Get file metadata."""
    return {
        'name': file_obj.name,
        'size': file_obj.size,
        'size_human': format_file_size(file_obj.size),
        'extension': get_file_extension(file_obj.name),
        'content_type': getattr(file_obj, 'content_type', 'unknown'),
    }


def format_file_size(size_bytes: int) -> str:
    """Format file size in human-readable format."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.1f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.1f} GB"


# Mapping of conversion types to their details
CONVERSION_MAP = {
    'pdf-to-word': {
        'name': 'PDF to Word',
        'description': 'Convert PDF documents to editable Word files',
        'input_types': ['pdf'],
        'output_format': 'docx',
        'icon': '📄',
        'color': 'blue',
    },
    'pdf-to-jpg': {
        'name': 'PDF to JPG',
        'description': 'Convert PDF pages to high-quality JPG images',
        'input_types': ['pdf'],
        'output_format': 'jpg',
        'icon': '🖼',
        'color': 'green',
    },
    'pdf-to-png': {
        'name': 'PDF to PNG',
        'description': 'Convert PDF pages to PNG images',
        'input_types': ['pdf'],
        'output_format': 'png',
        'icon': '🖼',
        'color': 'purple',
    },
    'pdf-to-text': {
        'name': 'PDF to Text',
        'description': 'Extract text from PDF documents',
        'input_types': ['pdf'],
        'output_format': 'txt',
        'icon': '📝',
        'color': 'orange',
    },
    'jpg-to-pdf': {
        'name': 'JPG to PDF',
        'description': 'Convert JPG images to PDF documents',
        'input_types': ['image'],
        'output_format': 'pdf',
        'icon': '📄',
        'color': 'red',
    },
    'png-to-pdf': {
        'name': 'PNG to PDF',
        'description': 'Convert PNG images to PDF documents',
        'input_types': ['image'],
        'output_format': 'pdf',
        'icon': '📄',
        'color': 'pink',
    },
    'jpg-to-png': {
        'name': 'JPG to PNG',
        'description': 'Convert JPG images to PNG format',
        'input_types': ['image'],
        'output_format': 'png',
        'icon': '🔄',
        'color': 'teal',
    },
    'png-to-jpg': {
        'name': 'PNG to JPG',
        'description': 'Convert PNG images to JPG format',
        'input_types': ['image'],
        'output_format': 'jpg',
        'icon': '🔄',
        'color': 'indigo',
    },
    'word-to-pdf': {
        'name': 'Word to PDF',
        'description': 'Convert Word documents to PDF',
        'input_types': ['document'],
        'output_format': 'pdf',
        'icon': '📄',
        'color': 'blue',
    },
    'text-to-pdf': {
        'name': 'Text to PDF',
        'description': 'Convert text files to PDF documents',
        'input_types': ['document'],
        'output_format': 'pdf',
        'icon': '📄',
        'color': 'gray',
    },
    'merge-pdf': {
        'name': 'Merge PDFs',
        'description': 'Combine multiple PDF files into one',
        'input_types': ['pdf'],
        'output_format': 'pdf',
        'icon': '📎',
        'color': 'violet',
        'multiple': True,
    },
    'split-pdf': {
        'name': 'Split PDF',
        'description': 'Split PDF into individual pages',
        'input_types': ['pdf'],
        'output_format': 'pdf',
        'icon': '✂️',
        'color': 'amber',
    },
    'compress-pdf': {
        'name': 'Compress PDF',
        'description': 'Reduce PDF file size',
        'input_types': ['pdf'],
        'output_format': 'pdf',
        'icon': '📦',
        'color': 'emerald',
    },
    'watermark-pdf': {
        'name': 'Watermark PDF',
        'description': 'Add text watermark to PDF',
        'input_types': ['pdf'],
        'output_format': 'pdf',
        'icon': '💧',
        'color': 'cyan',
    },
}
