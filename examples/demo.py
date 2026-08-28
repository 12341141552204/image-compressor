"""
Image Compressor - Example Usage

Demonstrates all major features of the image compressor tool.
"""

import subprocess
import sys
import os

def run(args):
    cmd = [sys.executable, "main.py"] + args
    print(f"\n{'='*60}")
    print(f"Running: {' '.join(cmd)}")
    print(f"{'='*60}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(f"Error: {result.stderr}")
    return result.returncode

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    os.chdir(parent_dir)

    print("Image Compressor - Demo")
    print("=" * 60)

    print("\n1. View image info:")
    print("   py -3 main.py info photo.jpg")

    print("\n2. Batch compress (dry run):")
    print("   py -3 main.py batch ./images/ --dry-run")

    print("\n3. Batch compress with quality 60:")
    print("   py -3 main.py batch ./images/ -q 60")

    print("\n4. Resize to max 800px width:")
    print("   py -3 main.py batch ./images/ -w 800")

    print("\n5. Convert to WebP:")
    print("   py -3 main.py batch ./images/ -f webp")

    print("\n6. Compress single file:")
    print("   py -3 main.py compress photo.jpg -q 70 -w 1200")

    print("\n" + "=" * 60)
    print("Demo complete!")
