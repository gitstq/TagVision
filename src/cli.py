"""
TagVision - Lightweight Local AI Image Intelligent Tagging & Batch Classification Engine
轻量级本地AI图像智能标注与批量分类引擎

Usage:
    tagvision tag <image_path> [options]
    tagvision batch <directory> [options]
    tagvision classify <image_path> --labels <labels> [options]
    tagvision export <directory> --format <format> [options]
    tagvision config [options]
    tagvision download-model [options]

Options:
    -t, --top-k <int>          Number of top tags to return [default: 10]
    -l, --labels <list>        Custom label list (comma-separated)
    -f, --format <format>      Export format: json, yaml, csv [default: json]
    -o, --output <path>        Output file path
    -m, --model <path>         Custom model path
    --threshold <float>        Confidence threshold [default: 0.1]
    --lang <lang>              Label language: en, zh, ja, ko [default: en]
    --recursive                Process directories recursively
    --extensions <list>        File extensions to process (comma-separated)
    --no-preview               Skip image preview in output
    -v, --verbose              Verbose output
    -q, --quiet                Quiet mode
    -h, --help                 Show help
    -V, --version              Show version
"""

import sys
import argparse
import os

from . import __version__


def create_parser() -> argparse.ArgumentParser:
    """Create the main argument parser."""
    parser = argparse.ArgumentParser(
        prog="tagvision",
        description="🏷️ TagVision - Lightweight Local AI Image Intelligent Tagging & Batch Classification Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  tagvision tag photo.jpg
  tagvision tag photo.jpg --top-k 5 --lang zh
  tagvision batch ./images --recursive --format csv --output tags.csv
  tagvision classify photo.jpg --labels "cat,dog,bird,fish"
  tagvision download-model
  tagvision config --model-path ./models
        """,
    )
    parser.add_argument("-V", "--version", action="version", version=f"TagVision v{__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # tag command
    tag_parser = subparsers.add_parser(
        "tag", help="🏷️ Tag a single image with AI-generated labels"
    )
    tag_parser.add_argument("image", help="Path to the image file")
    tag_parser.add_argument("-t", "--top-k", type=int, default=10, help="Number of top tags (default: 10)")
    tag_parser.add_argument("--lang", default="en", choices=["en", "zh", "ja", "ko"], help="Label language (default: en)")
    tag_parser.add_argument("--threshold", type=float, default=0.1, help="Confidence threshold (default: 0.1)")
    tag_parser.add_argument("-o", "--output", help="Output file path")
    tag_parser.add_argument("--no-preview", action="store_true", help="Skip image preview")
    tag_parser.add_argument("-v", "--verbose", action="store_true", help="Verbose output")

    # batch command
    batch_parser = subparsers.add_parser(
        "batch", help="📦 Batch tag all images in a directory"
    )
    batch_parser.add_argument("directory", help="Path to the directory")
    batch_parser.add_argument("-t", "--top-k", type=int, default=10, help="Number of top tags (default: 10)")
    batch_parser.add_argument("--lang", default="en", choices=["en", "zh", "ja", "ko"], help="Label language (default: en)")
    batch_parser.add_argument("--threshold", type=float, default=0.1, help="Confidence threshold (default: 0.1)")
    batch_parser.add_argument("-f", "--format", default="json", choices=["json", "yaml", "csv"], help="Export format (default: json)")
    batch_parser.add_argument("-o", "--output", help="Output file path")
    batch_parser.add_argument("--recursive", action="store_true", help="Process directories recursively")
    batch_parser.add_argument("--extensions", default="jpg,jpeg,png,gif,bmp,webp,tiff", help="File extensions (comma-separated)")
    batch_parser.add_argument("--no-preview", action="store_true", help="Skip image preview")
    batch_parser.add_argument("-v", "--verbose", action="store_true", help="Verbose output")
    batch_parser.add_argument("-q", "--quiet", action="store_true", help="Quiet mode")

    # classify command
    classify_parser = subparsers.add_parser(
        "classify", help="🎯 Classify an image against custom labels"
    )
    classify_parser.add_argument("image", help="Path to the image file")
    classify_parser.add_argument("-l", "--labels", required=True, help="Custom labels (comma-separated)")
    classify_parser.add_argument("-t", "--top-k", type=int, default=5, help="Number of top results (default: 5)")
    classify_parser.add_argument("--threshold", type=float, default=0.05, help="Confidence threshold (default: 0.05)")
    classify_parser.add_argument("-o", "--output", help="Output file path")
    classify_parser.add_argument("-v", "--verbose", action="store_true", help="Verbose output")

    # export command
    export_parser = subparsers.add_parser(
        "export", help="📤 Export tagging results in various formats"
    )
    export_parser.add_argument("directory", help="Path to the directory with tagged images")
    export_parser.add_argument("-f", "--format", default="json", choices=["json", "yaml", "csv"], help="Export format (default: json)")
    export_parser.add_argument("-o", "--output", help="Output file path")
    export_parser.add_argument("--recursive", action="store_true", help="Process directories recursively")

    # config command
    config_parser = subparsers.add_parser(
        "config", help="⚙️ Manage TagVision configuration"
    )
    config_parser.add_argument("--model-path", help="Set custom model path")
    config_parser.add_argument("--default-lang", choices=["en", "zh", "ja", "ko"], help="Set default language")
    config_parser.add_argument("--default-top-k", type=int, help="Set default top-k")
    config_parser.add_argument("--show", action="store_true", help="Show current configuration")
    config_parser.add_argument("--reset", action="store_true", help="Reset to default configuration")

    # download-model command
    dl_parser = subparsers.add_parser(
        "download-model", help="📥 Download the CLIP ONNX model"
    )
    dl_parser.add_argument("--model-dir", help="Custom model download directory")
    dl_parser.add_argument("--force", action="store_true", help="Force re-download")

    return parser


def main():
    """Main entry point."""
    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    from .commands import execute_command
    execute_command(args)


if __name__ == "__main__":
    main()
