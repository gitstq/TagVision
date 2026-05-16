"""
Download command - Download the CLIP ONNX model.
"""

import os
import sys
import urllib.request
import hashlib


MODEL_URLS = {
    "clip_vit_b32": {
        "vision": "https://huggingface.co/schmuell/clip-vit-base-patch32-onnx/resolve/main/vision_model.onnx",
        "text": "https://huggingface.co/schmuell/clip-vit-base-patch32-onnx/resolve/main/text_model.onnx",
        "tokenizer": "https://huggingface.co/schmuell/clip-vit-base-patch32-onnx/resolve/main/tokenizer.json",
    }
}


def _download_file(url: str, dest_path: str, desc: str = ""):
    """Download a file with progress display."""
    try:
        if desc:
            print(f"📥 Downloading {desc}...")

        def report_progress(block_num, block_size, total_size):
            if total_size > 0:
                downloaded = block_num * block_size
                percent = min(downloaded * 100 / total_size, 100)
                bar_len = 30
                filled = int(bar_len * percent / 100)
                bar = "█" * filled + "░" * (bar_len - filled)
                sys.stdout.write(f"\r   [{bar}] {percent:.1f}%")
                sys.stdout.flush()

        urllib.request.urlretrieve(url, dest_path, reporthook=report_progress)
        print()  # New line after progress bar
        return True
    except Exception as e:
        print(f"\n❌ Download failed: {e}")
        return False


def _file_hash(filepath: str) -> str:
    """Calculate SHA256 hash of a file."""
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for block in iter(lambda: f.read(8192), b""):
            sha256.update(block)
    return sha256.hexdigest()


def handle_download(args):
    """Handle the 'download-model' command."""
    from ..engine.config import TagVisionConfig
    from ..utils.display import print_banner

    print_banner()

    config = TagVisionConfig()
    model_dir = args.model_dir or config.get("model_path")

    # Create model directory
    os.makedirs(model_dir, exist_ok=True)
    print(f"📁 Model directory: {model_dir}")

    model_info = MODEL_URLS["clip_vit_b32"]
    total_files = len(model_info)
    success = 0
    skipped = 0

    for name, url in model_info.items():
        dest = os.path.join(model_dir, name + ".onnx" if name != "tokenizer" else name)

        # Check if file already exists
        if os.path.exists(dest) and not args.force:
            size_mb = os.path.getsize(dest) / (1024 * 1024)
            print(f"✅ Already exists: {name} ({size_mb:.1f} MB)")
            skipped += 1
            continue

        if _download_file(url, dest, name):
            size_mb = os.path.getsize(dest) / (1024 * 1024)
            print(f"   ✅ Saved: {dest} ({size_mb:.1f} MB)")
            success += 1
        else:
            print(f"   ❌ Failed to download: {name}")

    print(f"\n📊 Summary: {success} downloaded, {skipped} skipped, {total_files - success - skipped} failed")

    if success > 0:
        print(f"\n🎉 Model files ready in: {model_dir}")
        print(f"   Run 'tagvision tag <image>' to start tagging!")
