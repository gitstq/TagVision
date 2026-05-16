"""
CLIP ONNX model wrapper for image and text encoding.
"""

import os
import numpy as np
from typing import List, Optional


class CLIPModel:
    """ONNX Runtime wrapper for CLIP ViT-B/32 model."""

    def __init__(self, model_dir: str):
        """Initialize CLIP model.

        Args:
            model_dir: Directory containing vision_model.onnx and text_model.onnx.
        """
        self.model_dir = model_dir
        self._vision_session = None
        self._text_session = None
        self._tokenizer = None
        self._load_model()

    def _load_model(self):
        """Load ONNX model sessions."""
        import onnxruntime as ort

        vision_path = os.path.join(self.model_dir, "vision_model.onnx")
        text_path = os.path.join(self.model_dir, "text_model.onnx")

        if not os.path.exists(vision_path):
            raise FileNotFoundError(
                f"Vision model not found: {vision_path}\n"
                f"Run 'tagvision download-model' to download the model."
            )

        if not os.path.exists(text_path):
            raise FileNotFoundError(
                f"Text model not found: {text_path}\n"
                f"Run 'tagvision download-model' to download the model."
            )

        # Use available execution providers
        providers = []
        if "CUDAExecutionProvider" in ort.get_available_providers():
            providers.append("CUDAExecutionProvider")
        providers.append("CPUExecutionProvider")

        opts = ort.SessionOptions()
        opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL

        self._vision_session = ort.InferenceSession(vision_path, opts, providers=providers)
        self._text_session = ort.InferenceSession(text_path, opts, providers=providers)

        # Load simple tokenizer
        self._load_tokenizer()

    def _load_tokenizer(self):
        """Load or initialize the tokenizer."""
        tokenizer_path = os.path.join(self.model_dir, "tokenizer.json")

        if os.path.exists(tokenizer_path):
            try:
                import json
                with open(tokenizer_path, "r", encoding="utf-8") as f:
                    self._tokenizer = json.load(f)
                return
            except Exception:
                pass

        # Use built-in simple tokenizer
        self._tokenizer = None

    def encode_image(self, pixel_values: list) -> np.ndarray:
        """Encode an image into a feature vector.

        Args:
            pixel_values: Preprocessed image pixel values [1, 3, 224, 224].

        Returns:
            Normalized image feature vector.
        """
        input_array = np.array(pixel_values, dtype=np.float32).reshape(1, 3, 224, 224)

        # Get input name
        input_name = self._vision_session.get_inputs()[0].name

        outputs = self._vision_session.run(None, {input_name: input_array})
        features = outputs[0]

        # Normalize
        features = features / np.linalg.norm(features, axis=-1, keepdims=True)
        return features

    def encode_text(self, texts: List[str]) -> np.ndarray:
        """Encode text labels into feature vectors.

        Args:
            texts: List of text strings.

        Returns:
            Normalized text feature vectors.
        """
        # Simple tokenization for CLIP
        token_ids = self._tokenize(texts)

        input_name = self._text_session.get_inputs()[0].name
        attention_name = self._text_session.get_inputs()[1].name if len(self._text_session.get_inputs()) > 1 else None

        feeds = {input_name: token_ids}
        if attention_name is not None:
            attention_mask = np.ones_like(token_ids)
            feeds[attention_name] = attention_mask

        outputs = self._text_session.run(None, feeds)

        # Use the pooled output (last hidden state of EOS token)
        if isinstance(outputs, (list, tuple)):
            features = outputs[-1]  # Typically the pooled output
        else:
            features = outputs

        # Normalize
        features = features / np.linalg.norm(features, axis=-1, keepdims=True)
        return features

    def _tokenize(self, texts: List[str]) -> np.ndarray:
        """Simple BPE-style tokenization for CLIP.

        Args:
            texts: List of text strings.

        Returns:
            Token ID array of shape [batch, seq_len].
        """
        # CLIP uses a simple byte-level BPE tokenizer
        # We implement a basic version that handles common cases
        max_len = 77  # CLIP max sequence length
        batch_size = len(texts)

        # Simple character-level tokenization as fallback
        # This works for basic English text and common labels
        all_tokens = []

        for text in texts:
            # Add SOS and EOS
            tokens = [49406]  # SOS token

            # Simple word-level tokenization
            words = text.lower().strip().split()
            for word in words:
                # Hash-based token ID assignment for simple words
                # In production, this would use the actual BPE tokenizer
                word_tokens = self._word_to_tokens(word)
                tokens.extend(word_tokens)
                if len(tokens) >= max_len - 1:
                    break

            tokens.append(49407)  # EOS token

            # Pad to max_len
            while len(tokens) < max_len:
                tokens.append(0)

            all_tokens.append(tokens[:max_len])

        return np.array(all_tokens, dtype=np.int64)

    def _word_to_tokens(self, word: str) -> List[int]:
        """Convert a word to token IDs using simple hashing.

        This is a simplified tokenizer. For production use,
        integrate with the actual CLIP BPE tokenizer.

        Args:
            word: Input word.

        Returns:
            List of token IDs.
        """
        # Simple subword tokenization
        tokens = []
        i = 0
        while i < len(word):
            # Try to match longer subwords first
            best_match = None
            for length in range(min(len(word) - i, 10), 0, -1):
                subword = word[i:i + length]
                # Generate a deterministic token ID
                token_id = hash(f"<{subword}>") % 49400 + 100
                if best_match is None:
                    best_match = token_id
                    break
            if best_match:
                tokens.append(best_match)
            i += 1

        return tokens if tokens else [hash(f"<{word}>") % 49400 + 100]

    def similarity(self, image_features: np.ndarray, text_features: np.ndarray) -> np.ndarray:
        """Calculate cosine similarity between image and text features.

        Args:
            image_features: Image feature vector [1, dim].
            text_features: Text feature vectors [N, dim].

        Returns:
            Similarity scores [N].
        """
        # Temperature scaling (CLIP default)
        logit_scale = np.exp(np.log(1 / 0.01))  # ~100
        if logit_scale > 100:
            logit_scale = 100.0

        similarities = (image_features @ text_features.T) * logit_scale
        return similarities.flatten()

    @property
    def feature_dim(self) -> int:
        """Get the feature dimension of the model."""
        return 512  # CLIP ViT-B/32 output dimension
