#!/usr/bin/env python3
"""Image Compressor - Batch compress and resize images."""

import argparse
import os
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow is not installed.")
    print("Install it with: pip install Pillow")
    sys.exit(1)

SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff"}

FORMAT_MAP = {
    "jpg": "JPEG",
    "jpeg": "JPEG",
    "png": "PNG",
    "webp": "WEBP",
    "bmp": "BMP",
    "tiff": "TIFF",
}


def format_size(size_bytes):
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.2f} MB"


def compress_image(input_path, output_path, quality=85, max_width=None, max_height=None, output_format=None):
    try:
        img = Image.open(input_path)

        if img.mode in ("RGBA", "P") and output_format and output_format.upper() == "JPEG":
            img = img.convert("RGB")

        if max_width or max_height:
            orig_w, orig_h = img.size
            ratio = 1.0

            if max_width and orig_w > max_width:
                ratio = min(ratio, max_width / orig_w)
            if max_height and orig_h > max_height:
                ratio = min(ratio, max_height / orig_h)

            if ratio < 1.0:
                new_w = int(orig_w * ratio)
                new_h = int(orig_h * ratio)
                img = img.resize((new_w, new_h), Image.LANCZOS)

        save_format = output_format or img.format or "JPEG"

        save_kwargs = {}
        if save_format in ("JPEG", "WEBP"):
            save_kwargs["quality"] = quality
            save_kwargs["optimize"] = True
        elif save_format == "PNG":
            save_kwargs["optimize"] = True

        output_path.parent.mkdir(parents=True, exist_ok=True)
        img.save(output_path, format=save_format, **save_kwargs)
        img.close()

        return True
    except Exception as e:
        print(f"  Error: {e}")
        return False


def batch_compress(input_dir, output_dir=None, quality=85, max_width=None,
                   max_height=None, output_format=None, dry_run=False):
    input_path = Path(input_dir)

    if not input_path.exists():
        print(f"Error: Directory not found: {input_dir}")
        return

    if output_dir:
        output_path = Path(output_dir)
    else:
        output_path = input_path / "compressed"

    files = [f for f in input_path.rglob("*") if f.suffix.lower() in SUPPORTED_FORMATS]

    if not files:
        print(f"No supported images found in {input_dir}")
        print(f"Supported formats: {', '.join(SUPPORTED_FORMATS)}")
        return

    print(f"Found {len(files)} image(s)")
    print(f"Quality: {quality}")
    if max_width:
        print(f"Max width: {max_width}px")
    if max_height:
        print(f"Max height: {max_height}px")
    if output_format:
        print(f"Output format: {output_format}")
    if dry_run:
        print("[DRY RUN] No files will be modified")
    print()

    total_original = 0
    total_compressed = 0
    success_count = 0
    fail_count = 0

    for f in files:
        rel_path = f.relative_to(input_path)
        if output_format:
            out_name = f.stem + "." + output_format.lower()
        else:
            out_name = f.name

        out_file = output_path / rel_path.parent / out_name

        original_size = f.stat().st_size
        total_original += original_size

        print(f"  {rel_path} ({format_size(original_size)})")

        if dry_run:
            print(f"    -> {out_file} (preview)")
            continue

        ok = compress_image(f, out_file, quality, max_width, max_height, output_format)

        if ok and out_file.exists():
            new_size = out_file.stat().st_size
            total_compressed += new_size
            saved = (1 - new_size / original_size) * 100 if original_size > 0 else 0
            print(f"    -> {format_size(new_size)} (saved {saved:.1f}%)")
            success_count += 1
        else:
            total_compressed += original_size
            fail_count += 1

    print()
    print(f"Results: {success_count} succeeded, {fail_count} failed, {len(files)} total")

    if not dry_run and total_original > 0:
        print(f"Original total:   {format_size(total_original)}")
        print(f"Compressed total: {format_size(total_compressed)}")
        saved = (1 - total_compressed / total_original) * 100
        print(f"Space saved:      {format_size(total_original - total_compressed)} ({saved:.1f}%)")


def single_compress(input_file, output_file=None, quality=85, max_width=None,
                    max_height=None, output_format=None):
    input_path = Path(input_file)

    if not input_path.exists():
        print(f"Error: File not found: {input_file}")
        return

    if output_file:
        output_path = Path(output_file)
    else:
        stem = input_path.stem
        suffix = "." + output_format.lower() if output_format else input_path.suffix
        output_path = input_path.parent / f"{stem}_compressed{suffix}"

    original_size = input_path.stat().st_size

    print(f"Input:  {input_path.name} ({format_size(original_size)})")
    print(f"Output: {output_path.name}")

    ok = compress_image(input_path, output_path, quality, max_width, max_height, output_format)

    if ok and output_path.exists():
        new_size = output_path.stat().st_size
        saved = (1 - new_size / original_size) * 100 if original_size > 0 else 0
        print(f"Done!  {format_size(new_size)} (saved {saved:.1f}%)")
    else:
        print("Failed!")


def info_command(input_file):
    input_path = Path(input_file)

    if not input_path.exists():
        print(f"Error: File not found: {input_file}")
        return

    try:
        img = Image.open(input_path)
        size = input_path.stat().st_size
        print(f"File:     {input_path.name}")
        print(f"Format:   {img.format}")
        print(f"Size:     {img.size[0]}x{img.size[1]} px")
        print(f"Mode:     {img.mode}")
        print(f"File:     {format_size(size)}")
        img.close()
    except Exception as e:
        print(f"Error: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Batch compress and resize images",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Batch compress all images in a folder
  python main.py batch ./images/

  # Compress with custom quality
  python main.py batch ./images/ -q 60

  # Resize to max width 800px
  python main.py batch ./images/ -w 800

  # Convert to WebP
  python main.py batch ./images/ -f webp

  # Compress single file
  python main.py compress photo.jpg

  # View image info
  python main.py info photo.jpg
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    batch = subparsers.add_parser("batch", help="Batch compress images in a directory")
    batch.add_argument("input", help="Input directory")
    batch.add_argument("-o", "--output", help="Output directory (default: ./compressed)")
    batch.add_argument("-q", "--quality", type=int, default=85, help="Quality 1-100 (default: 85)")
    batch.add_argument("-w", "--width", type=int, help="Max width in pixels")
    batch.add_argument("-H", "--height", type=int, help="Max height in pixels")
    batch.add_argument("-f", "--format", choices=list(FORMAT_MAP.keys()), help="Convert to format")
    batch.add_argument("--dry-run", action="store_true", help="Preview without modifying")

    compress = subparsers.add_parser("compress", help="Compress a single image")
    compress.add_argument("input", help="Input file")
    compress.add_argument("-o", "--output", help="Output file path")
    compress.add_argument("-q", "--quality", type=int, default=85, help="Quality 1-100 (default: 85)")
    compress.add_argument("-w", "--width", type=int, help="Max width in pixels")
    compress.add_argument("-H", "--height", type=int, help="Max height in pixels")
    compress.add_argument("-f", "--format", choices=list(FORMAT_MAP.keys()), help="Convert to format")

    info = subparsers.add_parser("info", help="Show image information")
    info.add_argument("input", help="Image file")

    args = parser.parse_args()

    if args.command == "batch":
        batch_compress(
            args.input, args.output, args.quality,
            args.width, args.height, args.format, args.dry_run,
        )
    elif args.command == "compress":
        single_compress(
            args.input, args.output, args.quality,
            args.width, args.height, args.format,
        )
    elif args.command == "info":
        info_command(args.input)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
