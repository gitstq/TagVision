"""
Terminal display utilities for TagVision output.
"""

import os
import sys


# ANSI color codes
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"


def supports_color() -> bool:
    """Check if terminal supports color output."""
    if sys.platform == "win32":
        return os.environ.get("ANSICON") is not None or "256color" in os.environ.get("TERM", "")
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()


# Disable colors if terminal doesn't support them
if not supports_color():
    for attr in dir(Colors):
        if not attr.startswith("_") and isinstance(getattr(Colors, attr), str):
            setattr(Colors, attr, "")


def print_banner():
    """Print the TagVision banner."""
    banner = f"""
{Colors.CYAN}╔══════════════════════════════════════════════════╗
║                                                  ║
║   🏷️  TagVision v1.0.0                        ║
║   Lightweight Local AI Image Tagging Engine    ║
║   轻量级本地AI图像智能标注引擎                    ║
║                                                  ║
╚══════════════════════════════════════════════════╝{Colors.RESET}
"""
    print(banner)


def print_tag_result(result, show_preview: bool = True):
    """Print tagging results in a formatted table.

    Args:
        result: TagResult instance.
        show_preview: Whether to show image info preview.
    """
    data = result.to_dict()
    meta = data.get("metadata", {})
    model = data.get("model", {})

    # Image info
    if show_preview:
        print(f"\n{Colors.BOLD}📷 Image Information{Colors.RESET}")
        print(f"   📁 File:     {Colors.CYAN}{data['filename']}{Colors.RESET}")
        print(f"   📐 Size:     {meta.get('width', '?')} × {meta.get('height', '?')} px")
        print(f"   📦 Format:   {meta.get('format', '?').upper()}")
        file_size = meta.get("file_size", 0)
        if file_size > 1024 * 1024:
            size_str = f"{file_size / (1024 * 1024):.1f} MB"
        else:
            size_str = f"{file_size / 1024:.1f} KB"
        print(f"   💾 File Size: {size_str}")
        print()

    # Tags
    tags = data.get("tags", [])
    if not tags:
        print(f"{Colors.YELLOW}⚠️ No tags found above threshold{Colors.RESET}")
        return

    print(f"{Colors.BOLD}🏷️ Generated Tags{Colors.RESET} (Model: {model.get('name', 'CLIP')} | Lang: {model.get('language', 'en')})")
    print(f"   {'─' * 55}")

    # Find max tag length for alignment
    max_tag_len = max(len(t["tag"]) for t in tags)

    for tag in tags:
        rank = tag.get("rank", 0)
        name = tag.get("tag", "")
        score = tag.get("score", 0)

        # Score bar
        bar_len = 20
        filled = int(score * bar_len)
        bar = "█" * filled + "░" * (bar_len - filled)

        # Color based on score
        if score >= 0.8:
            color = Colors.GREEN
        elif score >= 0.5:
            color = Colors.YELLOW
        elif score >= 0.3:
            color = Colors.CYAN
        else:
            color = Colors.DIM

        rank_str = f"{Colors.DIM}#{rank:<3}{Colors.RESET}"
        tag_str = f"{color}{name:<{max_tag_len}}{Colors.RESET}"
        bar_str = f"{Colors.DIM}{bar}{Colors.RESET}"
        score_str = f"{color}{score:.1%}{Colors.RESET}"

        print(f"   {rank_str} {tag_str}  {bar_str} {score_str}")

    print(f"   {'─' * 55}")
    print(f"   {Colors.DIM}Evaluated {meta.get('total_labels_evaluated', '?')} labels | Showing top {len(tags)}{Colors.RESET}")


def print_classify_result(result, labels: list):
    """Print classification results.

    Args:
        result: ClassifyResult instance.
        labels: Original label list.
    """
    data = result.to_dict()
    classifications = data.get("classification", [])

    if not classifications:
        print(f"{Colors.YELLOW}⚠️ No classification results{Colors.RESET}")
        return

    print(f"\n{Colors.BOLD}🎯 Classification Results{Colors.RESET}")
    print(f"   {'─' * 50}")

    max_label_len = max(len(c["label"]) for c in classifications)

    for item in classifications:
        label = item["label"]
        score = item["score"]

        bar_len = 20
        filled = int(score * bar_len)
        bar = "█" * filled + "░" * (bar_len - filled)

        if score >= 0.5:
            color = Colors.GREEN
        elif score >= 0.2:
            color = Colors.YELLOW
        else:
            color = Colors.DIM

        label_str = f"{color}{label:<{max_label_len}}{Colors.RESET}"
        bar_str = f"{Colors.DIM}{bar}{Colors.RESET}"
        score_str = f"{color}{score:.1%}{Colors.RESET}"

        print(f"   {label_str}  {bar_str} {score_str}")

    print(f"   {'─' * 50}")
    print(f"   {Colors.GREEN}🏆 Best match: {classifications[0]['label']} ({classifications[0]['score']:.1%}){Colors.RESET}")


def print_batch_progress(current: int, total: int, filename: str):
    """Print batch processing progress.

    Args:
        current: Current item index.
        total: Total items.
        filename: Current file name.
    """
    percent = current * 100 / total
    bar_len = 30
    filled = int(bar_len * percent / 100)
    bar = "█" * filled + "░" * (bar_len - filled)

    sys.stdout.write(
        f"\r   [{Colors.CYAN}{bar}{Colors.RESET}] "
        f"{current}/{total} ({percent:.0f}%) "
        f"{Colors.DIM}{filename[:30]}{Colors.RESET}"
    )
    sys.stdout.flush()

    if current == total:
        print()


def print_batch_summary(results, errors, elapsed: float):
    """Print batch processing summary.

    Args:
        results: List of successful results.
        errors: List of (path, error) tuples.
        elapsed: Total elapsed time in seconds.
    """
    print(f"\n{Colors.BOLD}📊 Batch Processing Summary{Colors.RESET}")
    print(f"   {'─' * 40}")
    print(f"   ✅ Processed:  {Colors.GREEN}{len(results)}{Colors.RESET} image(s)")
    print(f"   ❌ Failed:     {Colors.RED}{len(errors)}{Colors.RESET} image(s)")
    print(f"   ⏱️  Total time:  {elapsed:.2f}s")

    if results:
        avg_time = elapsed / len(results)
        print(f"   ⚡ Avg speed:   {avg_time:.2f}s/image")

        # Stats
        all_tags = []
        for r in results:
            all_tags.extend(r.tags)
        unique_tags = set(t["tag"] for t in all_tags)
        print(f"   🏷️  Unique tags: {len(unique_tags)}")

    print(f"   {'─' * 40}")
