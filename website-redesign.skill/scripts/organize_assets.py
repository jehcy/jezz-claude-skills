#!/usr/bin/env python3
"""
Asset Organizer for Website Redesign Projects

Organizes downloaded images into categorized folders based on:
- File size (heroes vs thumbnails vs icons)
- Aspect ratio (landscape, portrait, square)
- File type (images vs videos)

Usage:
    python organize_assets.py /path/to/assets /path/to/organized
"""

import os
import sys
import shutil
from pathlib import Path
from PIL import Image


def get_image_info(filepath):
    """Get image dimensions and aspect ratio."""
    try:
        with Image.open(filepath) as img:
            width, height = img.size
            aspect_ratio = width / height if height > 0 else 0
            return {
                'width': width,
                'height': height,
                'aspect_ratio': aspect_ratio,
                'is_square': 0.95 <= aspect_ratio <= 1.05,
                'is_landscape': aspect_ratio > 1.2,
                'is_portrait': aspect_ratio < 0.8
            }
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return None


def categorize_image(filepath, info):
    """Determine category based on image properties."""
    width = info['width']
    height = info['height']

    # Icons: square, relatively small
    if info['is_square'] and width <= 1024:
        return 'icons'

    # Hero images: large, landscape
    if info['is_landscape'] and width >= 1920:
        return 'hero'

    # Feature images: medium landscape
    if info['is_landscape'] and 800 <= width < 1920:
        return 'features'

    # Thumbnails: small
    if width < 800 and height < 800:
        return 'thumbnails'

    # Portraits
    if info['is_portrait']:
        return 'portraits'

    # Default: miscellaneous
    return 'misc'


def organize_assets(source_dir, dest_dir):
    """
    Organize assets from source directory into categorized subdirectories.

    Args:
        source_dir: Source directory containing assets
        dest_dir: Destination directory for organized assets
    """
    source_path = Path(source_dir)
    dest_path = Path(dest_dir)

    if not source_path.exists():
        print(f"Error: Source directory '{source_dir}' does not exist")
        return

    # Create destination directory
    dest_path.mkdir(parents=True, exist_ok=True)

    # Image extensions
    image_extensions = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.bmp'}
    video_extensions = {'.mp4', '.webm', '.mov', '.avi'}

    # Stats
    stats = {
        'images': 0,
        'videos': 0,
        'skipped': 0,
        'categories': {}
    }

    print(f"Organizing assets from: {source_dir}")
    print(f"Destination: {dest_dir}")
    print("-" * 50)

    # Process all files
    for filepath in source_path.rglob('*'):
        if not filepath.is_file():
            continue

        ext = filepath.suffix.lower()

        # Handle videos
        if ext in video_extensions:
            video_dir = dest_path / 'videos'
            video_dir.mkdir(exist_ok=True)
            dest_file = video_dir / filepath.name
            shutil.copy2(filepath, dest_file)
            stats['videos'] += 1
            print(f"Video: {filepath.name} -> videos/")
            continue

        # Handle images
        if ext in image_extensions:
            info = get_image_info(filepath)
            if not info:
                stats['skipped'] += 1
                continue

            category = categorize_image(filepath, info)

            # Create category directory
            category_dir = dest_path / category
            category_dir.mkdir(exist_ok=True)

            # Copy file
            dest_file = category_dir / filepath.name
            shutil.copy2(filepath, dest_file)

            # Update stats
            stats['images'] += 1
            stats['categories'][category] = stats['categories'].get(category, 0) + 1

            print(f"Image: {filepath.name} ({info['width']}x{info['height']}) -> {category}/")
        else:
            stats['skipped'] += 1

    # Print summary
    print("\n" + "=" * 50)
    print("Organization Complete!")
    print("=" * 50)
    print(f"Total images processed: {stats['images']}")
    print(f"Total videos processed: {stats['videos']}")
    print(f"Files skipped: {stats['skipped']}")
    print("\nBreakdown by category:")
    for category, count in sorted(stats['categories'].items()):
        print(f"  {category}: {count} files")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python organize_assets.py <source_dir> <dest_dir>")
        print("\nExample:")
        print("  python organize_assets.py ./downloads ./assets")
        sys.exit(1)

    source_directory = sys.argv[1]
    destination_directory = sys.argv[2]

    organize_assets(source_directory, destination_directory)
