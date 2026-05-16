"""Unit tests for TagVision core engine."""

import os
import sys
import json
import tempfile
import pytest
from unittest.mock import patch, MagicMock

# Add src to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestTagVisionConfig:
    """Test configuration management."""

    def test_default_config(self):
        """Test default configuration values."""
        from src.engine.config import TagVisionConfig, DEFAULT_CONFIG

        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, "config.json")
            config = TagVisionConfig(config_path)

            assert config.get("language") == DEFAULT_CONFIG["language"]
            assert config.get("top_k") == DEFAULT_CONFIG["top_k"]
            assert config.get("threshold") == DEFAULT_CONFIG["threshold"]

    def test_set_and_get(self):
        """Test setting and getting configuration values."""
        from src.engine.config import TagVisionConfig
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, "config.json")
            config = TagVisionConfig(config_path)

            config.set("language", "zh")
            assert config.get("language") == "zh"

            config.set("top_k", 20)
            assert config.get("top_k") == 20

    def test_reset(self):
        """Test configuration reset."""
        from src.engine.config import TagVisionConfig
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, "config.json")
            config = TagVisionConfig(config_path)

            config.set("language", "ja")
            config.reset()
            assert config.get("language") == "en"

    def test_persistence(self):
        """Test configuration persistence across instances."""
        from src.engine.config import TagVisionConfig
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, "config.json")

            config1 = TagVisionConfig(config_path)
            config1.set("language", "ko")

            config2 = TagVisionConfig(config_path)
            assert config2.get("language") == "ko"


class TestLabels:
    """Test label management."""

    def test_get_all_labels_en(self):
        """Test getting all English labels."""
        from src.engine.labels import get_all_labels

        labels = get_all_labels("en")
        assert isinstance(labels, list)
        assert len(labels) > 100
        # Check no duplicates
        assert len(labels) == len(set(labels))

    def test_get_all_labels_zh(self):
        """Test getting all Chinese labels."""
        from src.engine.labels import get_all_labels

        labels = get_all_labels("zh")
        assert isinstance(labels, list)
        assert len(labels) > 100

    def test_get_category_labels(self):
        """Test getting labels for specific categories."""
        from src.engine.labels import get_category_labels

        objects = get_category_labels("en", ["objects"])
        assert len(objects) > 0
        assert "person" in objects or "cat" in objects

        scenes = get_category_labels("en", ["scenes"])
        assert len(scenes) > 0
        assert "indoor" in scenes or "outdoor" in scenes

    def test_invalid_language_fallback(self):
        """Test fallback to English for invalid language."""
        from src.engine.labels import get_all_labels

        labels = get_all_labels("invalid")
        en_labels = get_all_labels("en")
        assert labels == en_labels


class TestPreprocessing:
    """Test image preprocessing."""

    def test_resize_with_aspect_ratio_landscape(self):
        """Test resizing landscape image (width > height)."""
        from src.engine.preprocess import resize_with_aspect_ratio

        # Landscape: 800x600, shorter edge (height=600) -> 224
        w, h = resize_with_aspect_ratio(800, 600, 224)
        assert h == 224
        assert w == 298  # 800 * 224 / 600

    def test_resize_with_aspect_ratio_portrait(self):
        """Test resizing portrait image (height > width)."""
        from src.engine.preprocess import resize_with_aspect_ratio

        # Portrait: 600x800, shorter edge (width=600) -> 224
        w, h = resize_with_aspect_ratio(600, 800, 224)
        assert w == 224
        assert h == 298  # 800 * 224 / 600

    def test_resize_square(self):
        """Test resizing square image."""
        from src.engine.preprocess import resize_with_aspect_ratio

        w, h = resize_with_aspect_ratio(500, 500, 224)
        assert w == 224
        assert h == 224

    def test_center_crop(self):
        """Test center crop calculation."""
        from src.engine.preprocess import center_crop

        left, top, right, bottom = center_crop(300, 300, 224)
        assert left == 38
        assert top == 38
        assert right == 262
        assert bottom == 262

    def test_preprocess_image(self):
        """Test full image preprocessing pipeline."""
        from src.engine.preprocess import preprocess_image
        from PIL import Image

        # Create a test image
        img = Image.new("RGB", (256, 256), color=(128, 128, 128))
        result = preprocess_image(img)

        assert isinstance(result, list)
        assert len(result) == 3 * 224 * 224  # CHW flattened

    def test_validate_image_valid(self):
        """Test validating a valid image."""
        from src.engine.preprocess import validate_image
        from PIL import Image
        import tempfile

        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
            img = Image.new("RGB", (100, 100))
            img.save(f.name)
            result = validate_image(f.name)
            assert result is not None
            assert result[0] == 100
            assert result[1] == 100
            os.unlink(f.name)

    def test_validate_image_invalid(self):
        """Test validating an invalid file."""
        from src.engine.preprocess import validate_image
        import tempfile

        with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
            f.write(b"not an image")
            result = validate_image(f.name)
            assert result is None
            os.unlink(f.name)


class TestTagResult:
    """Test TagResult class."""

    def test_to_dict(self):
        """Test TagResult serialization."""
        from src.engine.tagger import TagResult

        result = TagResult(
            image_path="/test/image.jpg",
            tags=[
                {"tag": "cat", "score": 0.95, "rank": 1},
                {"tag": "pet", "score": 0.80, "rank": 2},
            ],
            metadata={"width": 800, "height": 600, "format": "jpg"},
            model_info={"name": "CLIP ViT-B/32", "language": "en"},
        )

        data = result.to_dict()
        assert data["filename"] == "image.jpg"
        assert len(data["tags"]) == 2
        assert data["tags"][0]["tag"] == "cat"
        assert data["metadata"]["width"] == 800

    def test_top_tags(self):
        """Test getting top N tags."""
        from src.engine.tagger import TagResult

        result = TagResult(
            image_path="/test/image.jpg",
            tags=[
                {"tag": "cat", "score": 0.95, "rank": 1},
                {"tag": "pet", "score": 0.80, "rank": 2},
                {"tag": "animal", "score": 0.70, "rank": 3},
            ],
        )

        top = result.top_tags(2)
        assert len(top) == 2
        assert top[0]["tag"] == "cat"


class TestClassifyResult:
    """Test ClassifyResult class."""

    def test_sorted_results(self):
        """Test classification result sorting."""
        from src.engine.tagger import ClassifyResult

        result = ClassifyResult(
            image_path="/test/image.jpg",
            labels=["cat", "dog", "bird"],
            scores=[0.1, 0.7, 0.2],
        )

        sorted_results = result.sorted_results
        assert sorted_results[0]["label"] == "dog"
        assert sorted_results[0]["score"] == 0.7
        assert sorted_results[-1]["label"] == "cat"

    def test_to_dict(self):
        """Test ClassifyResult serialization."""
        from src.engine.tagger import ClassifyResult

        result = ClassifyResult(
            image_path="/test/image.jpg",
            labels=["cat", "dog"],
            scores=[0.6, 0.4],
        )

        data = result.to_dict()
        assert data["filename"] == "image.jpg"
        assert len(data["classification"]) == 2


class TestFileUtils:
    """Test file utility functions."""

    def test_find_images(self):
        """Test finding images in a directory."""
        from src.utils.files import find_images
        from PIL import Image
        import tempfile

        with tempfile.TemporaryDirectory() as tmpdir:
            # Create test images
            Image.new("RGB", (10, 10)).save(os.path.join(tmpdir, "test1.png"))
            Image.new("RGB", (10, 10)).save(os.path.join(tmpdir, "test2.jpg"))
            with open(os.path.join(tmpdir, "readme.txt"), "w") as f:
                f.write("not an image")

            images = find_images(tmpdir)
            assert len(images) == 2

    def test_find_images_recursive(self):
        """Test recursive image finding."""
        from src.utils.files import find_images
        from PIL import Image
        import tempfile

        with tempfile.TemporaryDirectory() as tmpdir:
            subdir = os.path.join(tmpdir, "subdir")
            os.makedirs(subdir)

            Image.new("RGB", (10, 10)).save(os.path.join(tmpdir, "test1.png"))
            Image.new("RGB", (10, 10)).save(os.path.join(subdir, "test2.png"))

            images = find_images(tmpdir, recursive=True)
            assert len(images) == 2

            images_no_recurse = find_images(tmpdir, recursive=False)
            assert len(images_no_recurse) == 1

    def test_get_file_info(self):
        """Test getting file information."""
        from src.utils.files import get_file_info
        import tempfile

        with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as f:
            f.write(b"x" * 2048)
            path = f.name

        info = get_file_info(path)
        assert info["filename"].endswith(".jpg")
        assert info["size_bytes"] == 2048
        os.unlink(path)


class TestExportUtils:
    """Test export utility functions."""

    def test_save_json(self):
        """Test JSON export."""
        from src.utils.export import _save_json
        import tempfile

        data = [{"test": "value", "number": 42}]
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
            path = f.name

        _save_json(data, path)

        with open(path, "r", encoding="utf-8") as f:
            loaded = json.load(f)
        assert loaded == data
        os.unlink(path)

    def test_save_csv(self):
        """Test CSV export."""
        from src.utils.export import _save_csv
        import tempfile

        data = [
            {
                "filename": "test.jpg",
                "tags": [
                    {"rank": 1, "tag": "cat", "score": 0.95},
                    {"rank": 2, "tag": "pet", "score": 0.80},
                ],
            }
        ]
        with tempfile.NamedTemporaryFile(suffix=".csv", delete=False) as f:
            path = f.name

        _save_csv(data, path)

        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "filename" in content
        assert "cat" in content
        os.unlink(path)

    def test_save_yaml(self):
        """Test YAML export."""
        from src.utils.export import _save_yaml
        import tempfile

        data = [{"filename": "test.jpg", "tags": []}]
        with tempfile.NamedTemporaryFile(suffix=".yaml", delete=False) as f:
            path = f.name

        _save_yaml(data, path)

        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "TagVision" in content
        assert "test.jpg" in content
        os.unlink(path)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
