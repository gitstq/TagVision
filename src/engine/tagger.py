"""
Core image tagging engine - the heart of TagVision.
"""

import os
import time
import numpy as np
from typing import Optional, List, Dict, Any

from .config import TagVisionConfig
from .model import CLIPModel
from .preprocess import preprocess_image, validate_image
from .labels import get_all_labels, get_category_labels


class TagResult:
    """Represents the result of image tagging."""

    def __init__(
        self,
        image_path: str,
        tags: List[Dict[str, Any]],
        metadata: Optional[Dict[str, Any]] = None,
        model_info: Optional[Dict[str, str]] = None,
    ):
        self.image_path = image_path
        self.tags = tags
        self.metadata = metadata or {}
        self.model_info = model_info or {}
        self.timestamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            "image": self.image_path,
            "filename": os.path.basename(self.image_path),
            "tags": self.tags,
            "metadata": self.metadata,
            "model": self.model_info,
            "timestamp": self.timestamp,
        }

    def top_tags(self, n: int = 5) -> List[Dict[str, Any]]:
        """Get top N tags."""
        return self.tags[:n]


class ClassifyResult:
    """Represents the result of image classification."""

    def __init__(
        self,
        image_path: str,
        labels: List[str],
        scores: List[float],
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.image_path = image_path
        self.labels = labels
        self.scores = scores
        self.metadata = metadata or {}
        self.timestamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    @property
    def sorted_results(self) -> List[Dict[str, Any]]:
        """Get results sorted by score (descending)."""
        paired = list(zip(self.labels, self.scores))
        paired.sort(key=lambda x: x[1], reverse=True)
        return [
            {"label": label, "score": round(score, 4)}
            for label, score in paired
        ]

    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "image": self.image_path,
            "filename": os.path.basename(self.image_path),
            "classification": self.sorted_results,
            "metadata": self.metadata,
            "timestamp": self.timestamp,
        }


class ImageTagger:
    """Main image tagging engine using CLIP ONNX model."""

    def __init__(self, config: TagVisionConfig):
        """Initialize the image tagger.

        Args:
            config: TagVision configuration instance.
        """
        self.config = config
        self._model = None
        self._label_cache = {}

    @property
    def model(self) -> CLIPModel:
        """Lazy-load the CLIP model."""
        if self._model is None:
            model_dir = self.config.model_dir
            self._model = CLIPModel(model_dir)
        return self._model

    def tag_image(
        self,
        image_path: str,
        top_k: Optional[int] = None,
        threshold: Optional[float] = None,
        language: Optional[str] = None,
        categories: Optional[List[str]] = None,
    ) -> Optional[TagResult]:
        """Tag a single image with AI-generated labels.

        Args:
            image_path: Path to the image file.
            top_k: Number of top tags to return.
            threshold: Minimum confidence threshold.
            language: Label language (en, zh, ja, ko).
            categories: Label categories to use.

        Returns:
            TagResult or None if analysis fails.
        """
        from PIL import Image

        # Use config defaults if not specified
        top_k = top_k or self.config.get("top_k", 10)
        threshold = threshold or self.config.get("threshold", 0.1)
        language = language or self.config.get("language", "en")

        # Validate image
        validation = validate_image(image_path, self.config.get("max_image_size", 4096))
        if validation is None:
            return None

        width, height, fmt = validation

        # Load and preprocess image
        try:
            with Image.open(image_path) as img:
                # Convert to RGB if necessary
                if img.mode != "RGB":
                    img = img.convert("RGB")

                pixel_values = preprocess_image(img)
        except Exception as e:
            return None

        # Get labels for the specified language
        if categories:
            labels = get_category_labels(language, categories)
        else:
            labels = get_all_labels(language)

        if not labels:
            return None

        # Encode image and text
        try:
            image_features = self.model.encode_image(pixel_values)
            text_features = self.model.encode_text(labels)
            similarities = self.model.similarity(image_features, text_features)
        except Exception as e:
            return None

        # Build tag results
        tags = []
        for idx, (label, score) in enumerate(zip(labels, similarities)):
            # Apply sigmoid for probability-like scores
            prob = 1.0 / (1.0 + np.exp(-score))

            if prob >= threshold:
                tags.append({
                    "tag": label,
                    "score": round(float(prob), 4),
                    "rank": len(tags) + 1,
                })

        # Sort by score descending
        tags.sort(key=lambda x: x["score"], reverse=True)

        # Limit to top_k
        tags = tags[:top_k]

        # Update ranks after filtering
        for i, tag in enumerate(tags):
            tag["rank"] = i + 1

        return TagResult(
            image_path=image_path,
            tags=tags,
            metadata={
                "width": width,
                "height": height,
                "format": fmt,
                "file_size": os.path.getsize(image_path),
                "total_labels_evaluated": len(labels),
            },
            model_info={
                "name": "CLIP ViT-B/32",
                "framework": "ONNX Runtime",
                "feature_dim": self.model.feature_dim,
                "language": language,
            },
        )

    def classify_image(
        self,
        image_path: str,
        labels: List[str],
        top_k: Optional[int] = None,
        threshold: Optional[float] = None,
    ) -> Optional[ClassifyResult]:
        """Classify an image against custom labels.

        Args:
            image_path: Path to the image file.
            labels: Custom label list.
            top_k: Number of top results.
            threshold: Minimum confidence threshold.

        Returns:
            ClassifyResult or None if classification fails.
        """
        from PIL import Image

        top_k = top_k or self.config.get("top_k", 5)
        threshold = threshold or self.config.get("threshold", 0.05)

        # Validate image
        validation = validate_image(image_path, self.config.get("max_image_size", 4096))
        if validation is None:
            return None

        width, height, fmt = validation

        # Load and preprocess image
        try:
            with Image.open(image_path) as img:
                if img.mode != "RGB":
                    img = img.convert("RGB")
                pixel_values = preprocess_image(img)
        except Exception:
            return None

        # Encode image and text
        try:
            image_features = self.model.encode_image(pixel_values)
            text_features = self.model.encode_text(labels)
            similarities = self.model.similarity(image_features, text_features)
        except Exception:
            return None

        # Apply softmax for probability distribution
        exp_scores = np.exp(similarities - np.max(similarities))
        probabilities = exp_scores / exp_scores.sum()

        return ClassifyResult(
            image_path=image_path,
            labels=labels,
            scores=probabilities.tolist(),
            metadata={
                "width": width,
                "height": height,
                "format": fmt,
                "file_size": os.path.getsize(image_path),
            },
        )
