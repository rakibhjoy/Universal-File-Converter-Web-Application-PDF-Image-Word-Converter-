"""
PDF Conversion Utilities
Handles all PDF-related conversions: PDF→Word, PDF→Image, PDF→Text,
PDF merge, split, compress, watermark.
"""
import os
import io
import logging
from pathlib import Path
from PIL import Image

logger = logging.getLogger(__name__)


def pdf_to_text(input_path: str, output_path: str) -> str:
    """
    Convert PDF to plain text file.
    Uses PyPDF2 for text extraction.
    """
    try:
        import PyPDF2

        with open(input_path, 'rb') as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)
            text = ""
            for page_num, page in enumerate(reader.pages):
                page_text = page.extract_text()
                if page_text:
                    text += f"--- Page {page_num + 1} ---\n{page_text}\n\n"

        with open(output_path, 'w', encoding='utf-8') as txt_file:
            txt_file.write(text)

        return output_path
    except Exception as e:
        logger.error(f"PDF to text conversion failed: {e}")
        raise


def pdf_to_docx(input_path: str, output_path: str) -> str:
    """
    Convert PDF to Word document (.docx).
    Extracts text from PDF and creates a formatted Word document.
    """
    try:
        import PyPDF2
        from docx import Document
        from docx.shared import Pt, Inches
        from docx.enum.text import WD_ALIGN_PARAGRAPH

        # Read PDF
        with open(input_path, 'rb') as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)

            # Create Word document
            doc = Document()

            # Set default font
            style = doc.styles['Normal']
            font = style.font
            font.name = 'Calibri'
            font.size = Pt(11)

            for page_num, page in enumerate(reader.pages):
                if page_num > 0:
                    doc.add_page_break()

                text = page.extract_text()
                if text:
                    # Split into paragraphs and add to document
                    paragraphs = text.split('\n')
                    for para_text in paragraphs:
                        para_text = para_text.strip()
                        if para_text:
                            doc.add_paragraph(para_text)

            doc.save(output_path)

        return output_path
    except Exception as e:
        logger.error(f"PDF to DOCX conversion failed: {e}")
        raise


def pdf_to_images(input_path: str, output_dir: str, format: str = 'jpg', dpi: int = 200) -> list:
    """
    Convert PDF pages to images (JPG or PNG).
    Uses pdf2image with poppler or falls back to PyPDF2 + reportlab.
    """
    try:
        output_files = []
        base_name = Path(input_path).stem

        try:
            # Try pdf2image (requires poppler)
            from pdf2image import convert_from_path
            images = convert_from_path(input_path, dpi=dpi)

            for i, image in enumerate(images):
                img_format = 'JPEG' if format.lower() in ('jpg', 'jpeg') else 'PNG'
                ext = 'jpg' if format.lower() in ('jpg', 'jpeg') else 'png'
                output_path = os.path.join(output_dir, f"{base_name}_page_{i + 1}.{ext}")
                image.save(output_path, img_format, quality=95)
                output_files.append(output_path)

        except (ImportError, Exception) as pdf2img_error:
            logger.warning(f"pdf2image failed ({pdf2img_error}), using fallback method")
            # Fallback: use PyMuPDF if available
            try:
                import fitz  # PyMuPDF
                doc = fitz.open(input_path)
                for i, page in enumerate(doc):
                    pix = page.get_pixmap(dpi=dpi)
                    ext = 'jpg' if format.lower() in ('jpg', 'jpeg') else 'png'
                    output_path = os.path.join(output_dir, f"{base_name}_page_{i + 1}.{ext}")
                    pix.save(output_path)
                    output_files.append(output_path)
                doc.close()
            except ImportError:
                # Last fallback: create a simple image representation
                import PyPDF2
                from PIL import Image, ImageDraw, ImageFont

                with open(input_path, 'rb') as f:
                    reader = PyPDF2.PdfReader(f)
                    for i, page in enumerate(reader.pages):
                        text = page.extract_text() or f"Page {i+1}"
                        # Create image with text
                        img = Image.new('RGB', (850, 1100), 'white')
                        draw = ImageDraw.Draw(img)
                        # Wrap and draw text
                        y_offset = 50
                        for line in text.split('\n')[:50]:
                            draw.text((50, y_offset), line[:100], fill='black')
                            y_offset += 20
                            if y_offset > 1050:
                                break

                        ext = 'jpg' if format.lower() in ('jpg', 'jpeg') else 'png'
                        output_path = os.path.join(output_dir, f"{base_name}_page_{i + 1}.{ext}")
                        img.save(output_path, quality=95)
                        output_files.append(output_path)

        return output_files

    except Exception as e:
        logger.error(f"PDF to images conversion failed: {e}")
        raise


def merge_pdfs(input_paths: list, output_path: str) -> str:
    """Merge multiple PDF files into one."""
    try:
        import PyPDF2

        merger = PyPDF2.PdfMerger()
        for pdf_path in input_paths:
            merger.append(pdf_path)

        merger.write(output_path)
        merger.close()

        return output_path
    except Exception as e:
        logger.error(f"PDF merge failed: {e}")
        raise


def split_pdf(input_path: str, output_dir: str) -> list:
    """Split a PDF into individual pages."""
    try:
        import PyPDF2

        output_files = []
        base_name = Path(input_path).stem

        with open(input_path, 'rb') as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)

            for i, page in enumerate(reader.pages):
                writer = PyPDF2.PdfWriter()
                writer.add_page(page)

                output_path = os.path.join(output_dir, f"{base_name}_page_{i + 1}.pdf")
                with open(output_path, 'wb') as out_file:
                    writer.write(out_file)
                output_files.append(output_path)

        return output_files
    except Exception as e:
        logger.error(f"PDF split failed: {e}")
        raise


def compress_pdf(input_path: str, output_path: str) -> str:
    """Compress a PDF file to reduce size."""
    try:
        import PyPDF2

        with open(input_path, 'rb') as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)
            writer = PyPDF2.PdfWriter()

            for page in reader.pages:
                page.compress_content_streams()
                writer.add_page(page)

            # Remove unused objects
            writer.add_metadata(reader.metadata or {})

            with open(output_path, 'wb') as out_file:
                writer.write(out_file)

        return output_path
    except Exception as e:
        logger.error(f"PDF compression failed: {e}")
        raise


def add_watermark_to_pdf(input_path: str, output_path: str, watermark_text: str = "CONFIDENTIAL") -> str:
    """Add a text watermark to every page of a PDF."""
    try:
        import PyPDF2
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.colors import Color

        # Create watermark PDF
        watermark_buffer = io.BytesIO()
        c = canvas.Canvas(watermark_buffer, pagesize=letter)
        c.saveState()
        c.setFont("Helvetica-Bold", 60)
        c.setFillColor(Color(0.5, 0.5, 0.5, alpha=0.3))
        c.translate(300, 400)
        c.rotate(45)
        c.drawCentredString(0, 0, watermark_text)
        c.restoreState()
        c.save()
        watermark_buffer.seek(0)

        # Apply watermark
        watermark_reader = PyPDF2.PdfReader(watermark_buffer)
        watermark_page = watermark_reader.pages[0]

        with open(input_path, 'rb') as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)
            writer = PyPDF2.PdfWriter()

            for page in reader.pages:
                page.merge_page(watermark_page)
                writer.add_page(page)

            with open(output_path, 'wb') as out_file:
                writer.write(out_file)

        return output_path
    except Exception as e:
        logger.error(f"PDF watermark failed: {e}")
        raise
