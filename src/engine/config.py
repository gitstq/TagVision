"""
TagVision Configuration Manager.

Manages persistent configuration stored in ~/.tagvision/config.json.
"""

import os
import json
import copy


DEFAULT_CONFIG = {
    "model_path": "",
    "language": "en",
    "top_k": 10,
    "threshold": 0.1,
    "output_format": "json",
    "max_image_size": 4096,
    "batch_size": 1,
    "cache_embeddings": True,
}


class TagVisionConfig:
    """Manages TagVision configuration with file persistence."""

    def __init__(self, config_path: str = None):
        """Initialize configuration.

        Args:
            config_path: Optional custom config file path.
        """
        self._config_dir = os.path.expanduser("~/.tagvision")
        self.config_path = config_path or os.path.join(self._config_dir, "config.json")
        self._data = copy.deepcopy(DEFAULT_CONFIG)
        self._load()

    def _load(self):
        """Load configuration from file."""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    saved = json.load(f)
                    self._data.update(saved)
            except (json.JSONDecodeError, IOError):
                pass  # Use defaults on error

    def _save(self):
        """Save configuration to file."""
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2, ensure_ascii=False)

    def get(self, key: str, default=None):
        """Get a configuration value.

        Args:
            key: Configuration key.
            default: Default value if key not found.

        Returns:
            The configuration value.
        """
        return self._data.get(key, default)

    def set(self, key: str, value):
        """Set a configuration value.

        Args:
            key: Configuration key.
            value: Configuration value.
        """
        self._data[key] = value
        self._save()

    def reset(self):
        """Reset configuration to defaults."""
        self._data = copy.deepcopy(DEFAULT_CONFIG)
        self._save()

    def to_dict(self) -> dict:
        """Return configuration as dictionary."""
        return copy.deepcopy(self._data)

    @property
    def model_dir(self) -> str:
        """Get the model directory path."""
        path = self.get("model_path", "")
        if path and os.path.isabs(path):
            return path
        # Default model directory
        default_dir = os.path.join(self._config_dir, "models")
        os.makedirs(default_dir, exist_ok=True)
        return default_dir
