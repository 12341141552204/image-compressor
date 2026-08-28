# 🖼️ Image Compressor

批量压缩图片 — 调整质量 · 缩小尺寸 · 格式转换 · 命令行工具

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

| Feature | Description |
|---------|-------------|
| Batch Compress | Compress all images in a folder at once |
| Quality Control | Adjust quality from 1-100 |
| Resize | Limit max width/height while keeping aspect ratio |
| Format Conversion | Convert between JPG, PNG, WebP, BMP, TIFF |
| Space Saving Report | Shows original vs compressed size |
| Dry Run | Preview without modifying files |
| Recursive | Scans subdirectories automatically |

## 📦 Installation

```bash
# Clone
git clone https://github.com/12341141552204/image-compressor.git
cd image-compressor

# Install dependencies
pip install -r requirements.txt
```

## 🚀 Usage

### Batch compress all images in a folder

```bash
# Basic compression (quality 85)
python main.py batch ./images/

# High compression (smaller files, lower quality)
python main.py batch ./images/ -q 60

# Resize to max width 800px
python main.py batch ./images/ -w 800

# Convert to WebP (best compression)
python main.py batch ./images/ -f webp

# Preview only (no changes)
python main.py batch ./images/ --dry-run
```

### Compress a single image

```bash
python main.py compress photo.jpg
python main.py compress photo.jpg -q 70 -w 1200
python main.py compress photo.png -f webp -o output.webp
```

### View image info

```bash
python main.py info photo.jpg
```

Output:
```
File:     photo.jpg
Format:   JPEG
Size:     1920x1080 px
Mode:     RGB
File:     2.45 MB
```

## 📊 Example Output

```
$ python main.py batch ./photos/ -q 70 -w 1200

Found 15 image(s)
Quality: 70
Max width: 1200px

  photo1.jpg (3.45 MB)
    -> 412.30 KB (saved 88.1%)
  photo2.png (2.12 MB)
    -> 298.50 KB (saved 85.9%)
  ...

Results: 15 succeeded, 0 failed, 15 total
Original total:   42.35 MB
Compressed total: 5.21 MB
Space saved:      37.14 MB (87.7%)
```

## 🎯 Quality Guide

| Quality | File Size | Use Case |
|---------|-----------|----------|
| 90-100 | Large | Print, professional photos |
| 75-85 | Medium | Web images, general use |
| 50-70 | Small | Thumbnails, previews |
| 30-50 | Very small | Email attachments |

## 🔄 Format Comparison

| Format | Compression | Transparency | Best For |
|--------|-------------|-------------|----------|
| JPEG | Good | No | Photos |
| PNG | Lossless | Yes | Screenshots, graphics |
| WebP | Best | Yes | Web (modern browsers) |

## 📁 Supported Formats

JPG, JPEG, PNG, WebP, BMP, TIFF

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 📄 License

MIT License - see [LICENSE](LICENSE)

## 💖 Support

If this tool saves you time, consider supporting:

- [爱发电](https://afdian.com/a/JingJingZ)
