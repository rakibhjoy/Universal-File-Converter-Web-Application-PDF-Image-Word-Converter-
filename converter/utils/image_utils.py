"""
Image Conversion Utilities
Handles: JPG↔PNG, Image→PDF conversions.
"""
import os
import logging
from pathlib import Path
from PIL import Image

logger = logging.getLogger(__name__)


def image_to_pdf(input_path: str, output_path: str) -> str:
    """Convert an image (JPG/PNG/BMP/etc) to PDF."""
    try:
        img = Image.open(input_path)
        # Convert to RGB if necessary (RGBA can't be saved as PDF directly)
        if img.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if 'A' in img.mode else None)
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')

        img.save(output_path, 'PDF', resolution=100.0)
        return output_path
    except Exception as e:
        logger.error(f"Image to PDF conversion failed: {e}")
        raise


def images_to_pdf(input_paths: list, output_path: str) -> str:
    """Convert multiple images to a single PDF."""
    try:
        images = []
        for path in input_paths:
            img = Image.open(path)
            if img.mode in ('RGBA', 'LA', 'P'):
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if 'A' in img.mode else None)
                img = background
            elif img.mode != 'RGB':
                img = img.convert('RGB')
            images.append(img)

        if images:
            first_img = images[0]
            rest = images[1:] if len(images) > 1 else []
            first_img.save(output_path, 'PDF', resolution=100.0, save_all=True,
                          append_images=rest)

        return output_path
    except Exception as e:
        logger.error(f"Images to PDF conversion failed: {e}")
        raise


def convert_image_format(input_path: str, output_path: str, target_format: str = 'png') -> str:
    """Convert image between formats (JPG↔PNG, etc)."""
    try:
        img = Image.open(input_path)

        # Handle format-specific conversions
        if target_format.lower() in ('jpg', 'jpeg'):
            # JPEG doesn't support alpha channel
            if img.mode in ('RGBA', 'LA', 'P'):
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if 'A' in img.mode else None)
                img = background
            elif img.mode != 'RGB':
                img = img.convert('RGB')
            img.save(output_path, 'JPEG', quality=95, optimize=True)
        elif target_format.lower() == 'png':
            img.save(output_path, 'PNG', optimize=True)
        elif target_format.lower() == 'webp':
            img.save(output_path, 'WEBP', quality=95)
        elif target_format.lower() == 'bmp':
            img.save(output_path, 'BMP')
        else:
            img.save(output_path)

        return output_path
    except Exception as e:
        logger.error(f"Image format conversion failed: {e}")
        raise


def compress_image(input_path: str, output_path: str, quality: int = 70) -> str:
    """Compress an image to reduce file size."""
    try:
        img = Image.open(input_path)

        if img.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if 'A' in img.mode else None)
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')

        img.save(output_path, 'JPEG', quality=quality, optimize=True)
        return output_path
    except Exception as e:
        logger.error(f"Image compression failed: {e}")
        raise
