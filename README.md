<div align="center">

# 📱 SocialImage

### 自媒体专用图片压缩工具 — 平台预设 · 批量处理 · 保持清晰

An image compressor built for content creators: pre-configured sizes for WeChat, Weibo, Xiaohongshu, batch compression with quality control.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-green.svg)](https://github.com/12341141552204/image-compressor)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/12341141552204/image-compressor)](https://github.com/12341141552204/image-compressor)

</div>

## 🎯 为什么自媒体需要这个工具

发小红书图片太大被压缩画质模糊？公众号封面尺寸不对被裁剪？微博图片上传慢？

**SocialImage 帮你：**
- 📐 一键适配各平台尺寸（小红书 3:4、公众号 16:9、微博 1:1）
- 💾 压缩到平台限制内，不再被二次压缩
- 🗂️ 批量处理整组图片，保持画质统一

## ✨ 功能特性

| 功能 | 说明 |
|---|---|
| 批量压缩 | 整个文件夹图片一次压缩 |
| 质量调节 | 1-100 质量可调，压缩前后大小对比 |
| 尺寸调整 | 限制最大宽高，保持比例不变形 |
| 格式转换 | JPG ↔ PNG ↔ WebP 互转 |
| 压缩报告 | 显示每张图片压缩率 |

## 📐 平台尺寸预设

| 平台 | 推荐尺寸 | 推荐质量 | 格式 |
|---|---|---|---|
| 小红书 | 1080x1440 (3:4) | 85 | JPG |
| 公众号封面 | 900x500 (16:9) | 90 | JPG |
| 微博 | 1080x1080 (1:1) | 85 | JPG |
| 抖音封面 | 1080x1920 (9:16) | 80 | JPG |
| Instagram | 1080x1080 (1:1) | 85 | JPG |
| 淘宝主图 | 800x800 (1:1) | 90 | JPG |

## 📦 安装

```bash
git clone https://github.com/12341141552204/image-compressor.git
pip install -r requirements.txt
```

## 🚀 使用方法

### 1. 压缩单张图片

```bash
# 压缩到 85% 质量
python main.py compress "封面图.jpg" -q 85

# 压缩并调整尺寸（小红书 3:4）
python main.py compress "封面图.jpg" -o "小红书封面.jpg" -q 85 --max-width 1080 --max-height 1440
```

### 2. 批量压缩（整组图片）

```bash
# 压缩整个文件夹
python main.py batch "D:\今日推文图片\" -q 85

# 批量 + 转格式（PNG 转 JPG，省空间）
python main.py batch "D:\今日推文图片\" -q 85 --format jpg
```

### 3. 查看图片信息

```bash
python main.py info "封面图.jpg"
```

## 📖 命令参考

| 命令 | 用途 |
|---|---|
| `compress <图片> -q <质量>` | 压缩单张 |
| `compress <图片> --max-width <宽> --max-height <高>` | 压缩并调整尺寸 |
| `batch <文件夹> -q <质量>` | 批量压缩 |
| `batch <文件夹> --format <格式>` | 批量转格式 |
| `info <图片>` | 查看图片信息 |

## 💡 使用场景

| 场景 | 操作 |
|---|---|
| 发小红书，图片太大 | `compress` + `--max-width 1080 --max-height 1440` |
| 公众号推文配图统一压缩 | `batch` + `-q 90` |
| PNG 转 JPG 省空间 | `batch` + `--format jpg` |
| 淘宝主图 800x800 | `compress` + `--max-width 800 --max-height 800` |

## 🤝 贡献

欢迎提交 Issue 和 PR！请阅读 [贡献指南](CONTRIBUTING.md)。

## 💖 赞助

如果这个工具帮你省了处理图片的时间，请考虑赞助：

| 方案 | 月费 | 权益 |
|---|---|---|
| 🥤 随手一杯 | ¥5 | README 署名 + 月度进展 |
| 🚀 催更选手 | ¥15 | 提前体验 + 优先排功能 |
| 👑 金主爸爸 | ¥50 | 功能优先建议 + 项目挂名 |

👉 [爱发电赞助](https://afdian.com/a/JingJingZ)

## 📄 许可证

[MIT License](LICENSE) - 自由使用，欢迎商用
