"""
Image preprocessing utilities for CLIP model input.
"""

import os
import math
from typing import Tuple, Optional


def resize_with_aspect_ratio(
    width: int,
    height: int,
    target_size: int = 224,
) -> Tuple[int, int]:
    """Resize image dimensions maintaining aspect ratio.

    Args:
        width: Original width.
        height: Original height.
        target_size: Target size for the shorter edge.

    Returns:
        Tuple of (new_width, new_height).
    """
    if width < height:
        new_width = target_size
        new_height = int(height * target_size / width)
    else:
        new_height = target_size
        new_width = int(width * target_size / height)

    return new_width, new_height


def center_crop(
    width: int,
    height: int,
    crop_size: int = 224,
) -> Tuple[int, int, int, int]:
    """Calculate center crop coordinates.

    Args:
        width: Image width.
        height: Image height.
        crop_size: Size of the square crop.

    Returns:
        Tuple of (left, top, right, bottom).
    """
    left = (width - crop_size) // 2
    top = (height - crop_size) // 2
    right = left + crop_size
    bottom = top + crop_size
    return left, top, right, bottom


def preprocess_image(
    image,
    size: int = 224,
    mean: Tuple[float, ...] = (0.48145466, 0.4578275, 0.40821073),
    std: Tuple[float, ...] = (0.26862954, 0.26130258, 0.27577711),
) -> list:
    """Preprocess an image for CLIP model input.

    Converts PIL Image to a normalized float list suitable for ONNX inference.

    Args:
        image: PIL Image object.
        size: Target input size (default: 224 for CLIP ViT-B/32).
        mean: Normalization mean values (CLIP defaults).
        std: Normalization standard deviation values (CLIP defaults).

    Returns:
        Flat list of normalized pixel values [C * H * W].
    """
    import numpy as np

    # Resize maintaining aspect ratio
    new_w, new_h = resize_with_aspect_ratio(image.width, image.height, size)
    image = image.resize((new_w, new_h))

    # Center crop
    left, top, right, bottom = center_crop(new_w, new_h, size)
    image = image.crop((left, top, right, bottom))

    # Convert to RGB numpy array
    img_array = np.array(image.convert("RGB"), dtype=np.float32) / 255.0

    # Normalize
    mean_arr = np.array(mean, dtype=np.float32)
    std_arr = np.array(std, dtype=np.float32)
    img_array = (img_array - mean_arr) / std_arr

    # Transpose to CHW format and flatten
    img_array = img_array.transpose(2, 0, 1)  # HWC -> CHW
    return img_array.flatten().tolist()


def validate_image(path: str, max_size: int = 4096) -> Optional[Tuple[int, int, str]]:
    """Validate an image file.

    Args:
        path: Path to the image file.
        max_size: Maximum allowed dimension.

    Returns:
        Tuple of (width, height, format) or None if invalid.
    """
    try:
        from PIL import Image

        with Image.open(path) as img:
            img.verify()
            width, height = img.size

        if width > max_size or height > max_size:
            return None

        fmt = path.rsplit(".", 1)[-1].lower()
        return width, height, fmt
    except Exception:
        return None
