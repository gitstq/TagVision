# 🏷️ TagVision

> **Lightweight Local AI Image Intelligent Tagging & Batch Classification Engine**
> 轻量级本地AI图像智能标注与批量分类引擎

[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)

---

<a href="https://github.com/gitstq/TagVision">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
</a>
<a href="https://github.com/gitstq/TagVision">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
</a>
<a href="https://github.com/gitstq/TagVision">
  <img src="https://img.shields.io/badge/CLIP-ViT--B/32-orange.svg" alt="CLIP ViT-B/32">
</a>
<a href="https://github.com/gitstq/TagVision">
  <img src="https://img.shields.io/badge/ONNX_Runtime-Cross_Platform-purple.svg" alt="ONNX Runtime">
</a>

---

## 简体中文

### 🎉 项目介绍

**TagVision** 是一款轻量级、本地优先的AI图像智能标注与批量分类命令行工具。基于 **CLIP (ViT-B/32)** 模型，通过 **ONNX Runtime** 实现高效推理，完全在本地运行，无需任何云API密钥，保护您的数据隐私。

**解决的核心痛点：**
- 📁 拥有大量图片需要整理分类，手动标注效率极低
- 🔒 不希望将私人图片上传到云端AI服务
- 🏷️ 需要为图片库自动生成语义化标签，便于搜索和管理
- 🌐 需要多语言标签支持（中/英/日/韩）

**自研差异化亮点：**
- 🚀 **零外部API依赖** — 完全本地运行，数据不出设备
- 🌍 **四语标签支持** — 内置中/英/日/韩四套预定义标签体系
- 📦 **批量处理** — 支持递归扫描目录，一键标注整批图片
- 📊 **多格式导出** — JSON / YAML / CSV 三种格式导出结果
- 🎯 **自定义分类** — 支持传入自定义标签列表进行精准分类
- ⚡ **ONNX加速** — 支持CPU和GPU推理，自动选择最优执行后端
- 🏗️ **工程化设计** — 完善的配置管理、错误处理、进度显示

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🏷️ **智能标注** | 基于CLIP模型自动生成图像语义标签，支持150+预定义标签 |
| 🎯 **自定义分类** | 传入任意自定义标签列表，模型自动计算相似度排序 |
| 📦 **批量处理** | 递归扫描目录，支持jpg/png/gif/webp等主流格式 |
| 🌍 **多语言标签** | 内置中文/英文/日文/韩文四套标签体系 |
| 📊 **多格式导出** | 支持JSON、YAML、CSV三种格式，适配不同下游场景 |
| 🔒 **隐私优先** | 完全本地推理，无需网络连接，数据零泄露 |
| ⚡ **ONNX加速** | 基于ONNX Runtime，支持CUDA GPU加速 |
| ⚙️ **灵活配置** | 支持配置文件持久化，自定义模型路径、默认语言等 |
| 🖥️ **美观输出** | 彩色终端输出，可视化进度条和置信度柱状图 |

### 🚀 快速开始

#### 环境要求

- **Python** >= 3.8
- **操作系统**: Windows / macOS / Linux
- **硬件**: 至少2GB可用内存（GPU可选，用于加速推理）

#### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/TagVision.git
cd TagVision

# 安装依赖
pip install -r requirements.txt

# （可选）安装GPU加速支持
pip install onnxruntime-gpu
```

#### 下载模型

```bash
# 下载CLIP ONNX模型（首次使用必须执行）
python -m src.cli download-model
```

#### 使用示例

```bash
# 标注单张图片
python -m src.cli tag photo.jpg

# 标注单张图片（中文标签，显示前5个）
python -m src.cli tag photo.jpg --top-k 5 --lang zh

# 批量标注目录下所有图片
python -m src.cli batch ./images --recursive --format csv --output tags.csv

# 自定义分类
python -m src.cli classify photo.jpg --labels "猫,狗,鸟,鱼,兔子"

# 查看配置
python -m src.cli config --show

# 设置默认语言为中文
python -m src.cli config --default-lang zh
```

### 📖 详细使用指南

#### 标注命令 (`tag`)

```bash
python -m src.cli tag <图片路径> [选项]
```

| 选项 | 说明 | 默认值 |
|------|------|--------|
| `-t, --top-k` | 返回前N个标签 | 10 |
| `--lang` | 标签语言 (en/zh/ja/ko) | en |
| `--threshold` | 最低置信度阈值 | 0.1 |
| `-o, --output` | 输出文件路径 | - |
| `--no-preview` | 跳过图片信息预览 | false |
| `-v, --verbose` | 详细输出模式 | false |

#### 批量命令 (`batch`)

```bash
python -m src.cli batch <目录路径> [选项]
```

| 选项 | 说明 | 默认值 |
|------|------|--------|
| `-f, --format` | 导出格式 (json/yaml/csv) | json |
| `--recursive` | 递归处理子目录 | false |
| `--extensions` | 文件扩展名（逗号分隔） | jpg,jpeg,png,gif,bmp,webp,tiff |
| `-q, --quiet` | 安静模式 | false |

#### 分类命令 (`classify`)

```bash
python -m src.cli classify <图片路径> --labels "标签1,标签2,..."
```

#### 输出示例

```
╔══════════════════════════════════════════════════╗
║   🏷️  TagVision v1.0.0                        ║
║   Lightweight Local AI Image Tagging Engine    ║
╚══════════════════════════════════════════════════╝

📷 Image Information
   📁 File:     sunset.jpg
   📐 Size:     1920 × 1080 px
   📦 Format:   JPG
   💾 File Size: 2.3 MB

🏷️ Generated Tags (Model: CLIP ViT-B/32 | Lang: en)
   ────────────────────────────────────────────────
   #1   sunset         ████████████████████ 95.2%
   #2   ocean          ██████████████░░░░░ 78.4%
   #3   beach          ████████████░░░░░░░ 65.1%
   #4   nature         ██████████░░░░░░░░░ 52.3%
   #5   beautiful      ████████░░░░░░░░░░░ 41.7%
   ────────────────────────────────────────────────
   Evaluated 175 labels | Showing top 5
```

### 💡 设计思路与迭代规划

**设计理念：**
- **本地优先** — 所有推理在本地完成，保护用户隐私
- **零配置启动** — 开箱即用，自动下载和管理模型
- **CLI原生** — 命令行工具设计，便于集成到自动化流水线

**技术选型原因：**
- **CLIP ViT-B/32** — OpenAI开源的多模态模型，图像-文本理解能力强，模型体积适中（~350MB）
- **ONNX Runtime** — 跨平台推理框架，支持CPU/GPU，Python生态成熟
- **Pillow** — Python图像处理标准库，轻量可靠

**后续迭代计划：**
- [ ] 🖼️ 支持更多CLIP模型变体（ViT-L/14, ViT-B/16）
- [ ] 🔄 支持增量标注，避免重复处理已标注图片
- [ ] 🌐 添加Web UI界面
- [ ] 📱 支持EXIF元数据提取和标注
- [ ] 🔗 支持MCP协议集成

### 📦 打包与部署指南

```bash
# 使用pip安装（开发模式）
pip install -e .

# 安装后可直接使用
tagvision tag photo.jpg

# 运行测试
pytest tests/ -v

# 代码格式化
black src/ tests/

# 类型检查
mypy src/
```

### 🤝 贡献指南

欢迎贡献！请遵循以下步骤：

1. 🍴 Fork 本仓库
2. 🌿 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 💾 提交更改 (`git commit -m 'feat: 添加某个特性'`)
4. 📤 推送分支 (`git push origin feature/amazing-feature`)
5. 🎉 创建Pull Request

**提交规范：**
- `feat:` 新增功能
- `fix:` 修复问题
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具相关

### 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

## 繁體中文

### 🎉 專案介紹

**TagVision** 是一款輕量級、本地優先的AI圖像智慧標註與批量分類命令列工具。基於 **CLIP (ViT-B/32)** 模型，透過 **ONNX Runtime** 實現高效推理，完全在本地運行，無需任何雲端API金鑰，保護您的資料隱私。

**解決的核心痛點：**
- 📁 擁有大量圖片需要整理分類，手動標註效率極低
- 🔒 不希望將私人圖片上傳到雲端AI服務
- 🏷️ 需要為圖片庫自動生成語義化標籤，便於搜尋和管理
- 🌐 需要多語言標籤支援（中/英/日/韓）

**自研差異化亮點：**
- 🚀 **零外部API依賴** — 完全本地運行，資料不出裝置
- 🌍 **四語標籤支援** — 內建中/英/日/韓四套預定義標籤體系
- 📦 **批量處理** — 支援遞迴掃描目錄，一鍵標註整批圖片
- 📊 **多格式匯出** — JSON / YAML / CSV 三種格式匯出結果
- 🎯 **自訂分類** — 支援傳入自訂標籤清單進行精準分類
- ⚡ **ONNX加速** — 支援CPU和GPU推理，自動選擇最優執行後端
- 🏗️ **工程化設計** — 完善的設定管理、錯誤處理、進度顯示

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🏷️ **智慧標註** | 基於CLIP模型自動生成圖像語義標籤，支援150+預定義標籤 |
| 🎯 **自訂分類** | 傳入任意自訂標籤清單，模型自動計算相似度排序 |
| 📦 **批量處理** | 遞迴掃描目錄，支援jpg/png/gif/webp等主流格式 |
| 🌍 **多語言標籤** | 內建中文/英文/日文/韓文四套標籤體系 |
| 📊 **多格式匯出** | 支援JSON、YAML、CSV三種格式，適配不同下游場景 |
| 🔒 **隱私優先** | 完全本地推理，無需網路連接，資料零洩漏 |
| ⚡ **ONNX加速** | 基於ONNX Runtime，支援CUDA GPU加速 |
| ⚙️ **靈活配置** | 支援設定檔持久化，自訂模型路徑、預設語言等 |
| 🖥️ **美觀輸出** | 彩色終端輸出，視覺化進度條和置信度柱狀圖 |

### 🚀 快速開始

#### 環境需求

- **Python** >= 3.8
- **作業系統**: Windows / macOS / Linux
- **硬體**: 至少2GB可用記憶體（GPU可選，用於加速推理）

#### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/TagVision.git
cd TagVision

# 安裝依賴
pip install -r requirements.txt

# （可選）安裝GPU加速支援
pip install onnxruntime-gpu
```

#### 下載模型

```bash
# 下載CLIP ONNX模型（首次使用必須執行）
python -m src.cli download-model
```

#### 使用範例

```bash
# 標註單張圖片
python -m src.cli tag photo.jpg

# 標註單張圖片（中文標籤，顯示前5個）
python -m src.cli tag photo.jpg --top-k 5 --lang zh

# 批量標註目錄下所有圖片
python -m src.cli batch ./images --recursive --format csv --output tags.csv

# 自訂分類
python -m src.cli classify photo.jpg --labels "貓,狗,鳥,魚,兔子"

# 查看配置
python -m src.cli config --show
```

### 📖 詳細使用指南

#### 標註指令 (`tag`)

```bash
python -m src.cli tag <圖片路徑> [選項]
```

| 選項 | 說明 | 預設值 |
|------|------|--------|
| `-t, --top-k` | 回傳前N個標籤 | 10 |
| `--lang` | 標籤語言 (en/zh/ja/ko) | en |
| `--threshold` | 最低置信度閾值 | 0.1 |
| `-o, --output` | 輸出檔案路徑 | - |
| `--no-preview` | 跳過圖片資訊預覽 | false |
| `-v, --verbose` | 詳細輸出模式 | false |

#### 批量指令 (`batch`)

```bash
python -m src.cli batch <目錄路徑> [選項]
```

| 選項 | 說明 | 預設值 |
|------|------|--------|
| `-f, --format` | 匯出格式 (json/yaml/csv) | json |
| `--recursive` | 遞迴處理子目錄 | false |
| `--extensions` | 檔案副檔名（逗號分隔） | jpg,jpeg,png,gif,bmp,webp,tiff |
| `-q, --quiet` | 安靜模式 | false |

#### 分類指令 (`classify`)

```bash
python -m src.cli classify <圖片路徑> --labels "標籤1,標籤2,..."
```

### 💡 設計思路與迭代規劃

**設計理念：**
- **本地優先** — 所有推理在本地完成，保護使用者隱私
- **零配置啟動** — 開箱即用，自動下載和管理模型
- **CLI原生** — 命令列工具設計，便於整合到自動化流水線

**後續迭代計畫：**
- [ ] 🖼️ 支援更多CLIP模型變體（ViT-L/14, ViT-B/16）
- [ ] 🔄 支援增量標註，避免重複處理已標註圖片
- [ ] 🌐 新增Web UI介面
- [ ] 📱 支援EXIF元資料擷取和標註
- [ ] 🔗 支援MCP協議整合

### 📦 打包與部署指南

```bash
# 使用pip安裝（開發模式）
pip install -e .

# 安裝後可直接使用
tagvision tag photo.jpg

# 執行測試
pytest tests/ -v
```

### 🤝 貢獻指南

歡迎貢獻！請遵循以下步驟：

1. 🍴 Fork 本倉庫
2. 🌿 建立特性分支 (`git checkout -b feature/amazing-feature`)
3. 💾 提交變更 (`git commit -m 'feat: 新增某個特性'`)
4. 📤 推送分支 (`git push origin feature/amazing-feature`)
5. 🎉 建立Pull Request

### 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

## English

### 🎉 Introduction

**TagVision** is a lightweight, local-first AI image intelligent tagging and batch classification CLI tool. Powered by **CLIP (ViT-B/32)** model with **ONNX Runtime** for efficient inference, it runs entirely on your local machine — no cloud API keys required, keeping your data private.

**Core Problems Solved:**
- 📁 Managing large image collections is tedious without automated tagging
- 🔒 Uploading private photos to cloud AI services raises privacy concerns
- 🏷️ Need semantic labels for image libraries to enable search and organization
- 🌐 Require multi-language tag support (Chinese/English/Japanese/Korean)

**Differentiation Highlights:**
- 🚀 **Zero Cloud Dependency** — Runs 100% locally, your data never leaves your device
- 🌍 **4-Language Labels** — Built-in label sets in Chinese, English, Japanese, and Korean
- 📦 **Batch Processing** — Recursive directory scanning, tag entire collections in one go
- 📊 **Multi-Format Export** — JSON / YAML / CSV export for different downstream use cases
- 🎯 **Custom Classification** — Pass any custom label list for targeted classification
- ⚡ **ONNX Acceleration** — CPU and GPU inference support with automatic backend selection
- 🏗️ **Engineering Quality** — Config management, error handling, progress display

### ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🏷️ **Smart Tagging** | Auto-generate semantic image labels using CLIP, 150+ predefined labels |
| 🎯 **Custom Classification** | Pass any custom label list, model ranks by similarity automatically |
| 📦 **Batch Processing** | Recursive directory scanning, supports jpg/png/gif/webp formats |
| 🌍 **Multi-Language Labels** | Built-in Chinese, English, Japanese, Korean label sets |
| 📊 **Multi-Format Export** | JSON, YAML, CSV formats for different downstream scenarios |
| 🔒 **Privacy First** | Fully local inference, no internet required, zero data leakage |
| ⚡ **ONNX Acceleration** | ONNX Runtime powered, CUDA GPU acceleration supported |
| ⚙️ **Flexible Config** | Persistent config file, custom model path, default language, etc. |
| 🖥️ **Beautiful Output** | Colorized terminal output, visual progress bars and confidence charts |

### 🚀 Quick Start

#### Requirements

- **Python** >= 3.8
- **OS**: Windows / macOS / Linux
- **Hardware**: At least 2GB available RAM (GPU optional for faster inference)

#### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/TagVision.git
cd TagVision

# Install dependencies
pip install -r requirements.txt

# (Optional) Install GPU acceleration support
pip install onnxruntime-gpu
```

#### Download Model

```bash
# Download CLIP ONNX model (required for first-time use)
python -m src.cli download-model
```

#### Usage Examples

```bash
# Tag a single image
python -m src.cli tag photo.jpg

# Tag with Chinese labels, show top 5
python -m src.cli tag photo.jpg --top-k 5 --lang zh

# Batch tag all images in a directory
python -m src.cli batch ./images --recursive --format csv --output tags.csv

# Custom classification
python -m src.cli classify photo.jpg --labels "cat,dog,bird,fish,rabbit"

# View configuration
python -m src.cli config --show

# Set default language to Chinese
python -m src.cli config --default-lang zh
```

### 📖 Detailed Usage Guide

#### Tag Command (`tag`)

```bash
python -m src.cli tag <image_path> [options]
```

| Option | Description | Default |
|--------|-------------|---------|
| `-t, --top-k` | Number of top tags to return | 10 |
| `--lang` | Label language (en/zh/ja/ko) | en |
| `--threshold` | Minimum confidence threshold | 0.1 |
| `-o, --output` | Output file path | - |
| `--no-preview` | Skip image info preview | false |
| `-v, --verbose` | Verbose output mode | false |

#### Batch Command (`batch`)

```bash
python -m src.cli batch <directory> [options]
```

| Option | Description | Default |
|--------|-------------|---------|
| `-f, --format` | Export format (json/yaml/csv) | json |
| `--recursive` | Process subdirectories recursively | false |
| `--extensions` | File extensions (comma-separated) | jpg,jpeg,png,gif,bmp,webp,tiff |
| `-q, --quiet` | Quiet mode | false |

#### Classify Command (`classify`)

```bash
python -m src.cli classify <image_path> --labels "label1,label2,..."
```

#### Output Example

```
╔══════════════════════════════════════════════════╗
║   🏷️  TagVision v1.0.0                        ║
║   Lightweight Local AI Image Tagging Engine    ║
╚══════════════════════════════════════════════════╝

📷 Image Information
   📁 File:     sunset.jpg
   📐 Size:     1920 × 1080 px
   📦 Format:   JPG
   💾 File Size: 2.3 MB

🏷️ Generated Tags (Model: CLIP ViT-B/32 | Lang: en)
   ────────────────────────────────────────────────
   #1   sunset         ████████████████████ 95.2%
   #2   ocean          ██████████████░░░░░ 78.4%
   #3   beach          ████████████░░░░░░░ 65.1%
   #4   nature         ██████████░░░░░░░░░ 52.3%
   #5   beautiful      ████████░░░░░░░░░░░ 41.7%
   ────────────────────────────────────────────────
   Evaluated 175 labels | Showing top 5
```

### 💡 Design Philosophy & Roadmap

**Design Principles:**
- **Local First** — All inference runs locally, protecting user privacy
- **Zero Config Start** — Works out of the box, auto-downloads and manages models
- **CLI Native** — Designed as a command-line tool for easy integration into pipelines

**Tech Stack Choices:**
- **CLIP ViT-B/32** — OpenAI's open-source multimodal model, strong image-text understanding, moderate size (~350MB)
- **ONNX Runtime** — Cross-platform inference framework with CPU/GPU support, mature Python ecosystem
- **Pillow** — Standard Python image processing library, lightweight and reliable

**Roadmap:**
- [ ] 🖼️ Support more CLIP model variants (ViT-L/14, ViT-B/16)
- [ ] 🔄 Incremental tagging to avoid reprocessing tagged images
- [ ] 🌐 Web UI interface
- [ ] 📱 EXIF metadata extraction and tagging
- [ ] 🔗 MCP protocol integration

### 📦 Build & Deploy

```bash
# Install in development mode
pip install -e .

# Use directly after installation
tagvision tag photo.jpg

# Run tests
pytest tests/ -v

# Code formatting
black src/ tests/

# Type checking
mypy src/
```

### 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. 🍴 Fork this repository
2. 🌿 Create a feature branch (`git checkout -b feature/amazing-feature`)
3. 💾 Commit your changes (`git commit -m 'feat: add some feature'`)
4. 📤 Push to the branch (`git push origin feature/amazing-feature`)
5. 🎉 Create a Pull Request

**Commit Convention:**
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test related
- `chore:` Build/tooling related

### 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">
  Built with ❤️ by <a href="https://github.com/gitstq">TagVision Team</a>
</p>
