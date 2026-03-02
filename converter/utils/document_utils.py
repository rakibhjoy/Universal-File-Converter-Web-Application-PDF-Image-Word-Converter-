"""
Document Conversion Utilities
Handles: Word→PDF, Text→PDF conversions.
"""
import os
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def docx_to_pdf(input_path: str, output_path: str) -> str:
    """
    Convert Word document (.docx) to PDF.
    Uses reportlab to create PDF from extracted docx content.
    """
    try:
        from docx import Document
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        from reportlab.lib.units import inch
        from reportlab.lib.enums import TA_LEFT

        # Read Word document
        doc = Document(input_path)

        # Create PDF
        pdf = SimpleDocTemplate(output_path, pagesize=letter,
                               rightMargin=72, leftMargin=72,
                               topMargin=72, bottomMargin=72)

        styles = getSampleStyleSheet()
        # Custom style for body text
        body_style = ParagraphStyle(
            'CustomBody',
            parent=styles['Normal'],
            fontSize=11,
            leading=14,
            spaceAfter=6,
            alignment=TA_LEFT,
        )
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading1'],
            fontSize=16,
            leading=20,
            spaceAfter=12,
            spaceBefore=12,
        )

        story = []

        for para in doc.paragraphs:
            text = para.text.strip()
            if not text:
                story.append(Spacer(1, 6))
                continue

            # Escape special XML characters for reportlab
            text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

            if para.style.name.startswith('Heading'):
                story.append(Paragraph(text, heading_style))
            else:
                story.append(Paragraph(text, body_style))

        if story:
            pdf.build(story)
        else:
            # Empty document - create a blank PDF
            pdf.build([Spacer(1, 1)])

        return output_path
    except Exception as e:
        logger.error(f"DOCX to PDF conversion failed: {e}")
        raise


def text_to_pdf(input_path: str, output_path: str) -> str:
    """Convert a text file to PDF."""
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        from reportlab.lib.units import inch

        # Read text file
        with open(input_path, 'r', encoding='utf-8', errors='replace') as f:
            text_content = f.read()

        # Create PDF
        pdf = SimpleDocTemplate(output_path, pagesize=letter,
                               rightMargin=72, leftMargin=72,
                               topMargin=72, bottomMargin=72)

        styles = getSampleStyleSheet()
        code_style = ParagraphStyle(
            'CodeStyle',
            parent=styles['Normal'],
            fontName='Courier',
            fontSize=10,
            leading=13,
            spaceAfter=4,
        )

        story = []
        for line in text_content.split('\n'):
            # Escape special chars
            line = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            line = line.replace(' ', '&nbsp;')  # Preserve spaces
            if line.strip():
                story.append(Paragraph(line, code_style))
            else:
                story.append(Spacer(1, 10))

        if story:
            pdf.build(story)
        else:
            pdf.build([Spacer(1, 1)])

        return output_path
    except Exception as e:
        logger.error(f"Text to PDF conversion failed: {e}")
        raise


def pdf_to_text_simple(input_path: str, output_path: str) -> str:
    """Simple PDF to text extraction."""
    try:
        import PyPDF2

        with open(input_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            text = ""
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n\n"

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)

        return output_path
    except Exception as e:
        logger.error(f"PDF to text failed: {e}")
        raise
