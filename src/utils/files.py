"""
File utilities for finding and validating image files.
"""

import os
from typing import List


# Supported image extensions
DEFAULT_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".gif", ".bmp",
    ".webp", ".tiff", ".tif", ".svg", ".ico",
}


def find_images(
    directory: str,
    extensions: List[str] = None,
    recursive: bool = False,
) -> List[str]:
    """Find all image files in a directory.

    Args:
        directory: Path to search.
        extensions: List of file extensions (without dots).
        recursive: Whether to search subdirectories.

    Returns:
        Sorted list of image file paths.
    """
    if extensions:
        ext_set = {f".{e.strip().lower()}" for e in extensions}
    else:
        ext_set = DEFAULT_EXTENSIONS

    images = []

    if recursive:
        for root, dirs, files in os.walk(directory):
            dirs.sort()  # Consistent ordering
            for fname in sorted(files):
                fpath = os.path.join(root, fname)
                if os.path.splitext(fname)[1].lower() in ext_set:
                    images.append(fpath)
    else:
        for fname in sorted(os.listdir(directory)):
            fpath = os.path.join(directory, fname)
            if os.path.isfile(fpath) and os.path.splitext(fname)[1].lower() in ext_set:
                images.append(fpath)

    return images


def get_file_info(path: str) -> dict:
    """Get basic file information.

    Args:
        path: Path to the file.

    Returns:
        Dictionary with file metadata.
    """
    stat = os.stat(path)
    return {
        "path": path,
        "filename": os.path.basename(path),
        "extension": os.path.splitext(path)[1].lower(),
        "size_bytes": stat.st_size,
        "size_kb": round(stat.st_size / 1024, 1),
        "size_mb": round(stat.st_size / (1024 * 1024), 2),
    }


def ensure_directory(path: str) -> str:
    """Ensure a directory exists, creating it if necessary.

    Args:
        path: Directory path.

    Returns:
        The directory path.
    """
    os.makedirs(path, exist_ok=True)
    return path
