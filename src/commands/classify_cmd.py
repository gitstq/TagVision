"""
Classify command - Classify an image against custom labels.
"""

import os
import sys
import time


def handle_classify(args):
    """Handle the 'classify' command."""
    from ..engine.tagger import ImageTagger
    from ..engine.config import TagVisionConfig
    from ..utils.display import print_banner, print_classify_result
    from ..utils.export import save_single_result

    print_banner()

    image_path = args.image
    labels = [label.strip() for label in args.labels.split(",")]

    if len(labels) < 2:
        print("❌ At least 2 labels are required for classification")
        sys.exit(1)

    # Validate image path
    if not os.path.exists(image_path):
        print(f"❌ Image not found: {image_path}")
        sys.exit(1)

    # Initialize config and tagger
    config = TagVisionConfig()
    config.set("top_k", args.top_k)
    config.set("threshold", args.threshold)

    if args.verbose:
        print(f"🔍 Loading model...")
        start_time = time.time()

    tagger = ImageTagger(config)

    if args.verbose:
        elapsed = time.time() - start_time
        print(f"✅ Model loaded in {elapsed:.2f}s")

    # Classify the image
    if args.verbose:
        print(f"🎯 Classifying: {os.path.basename(image_path)}")
        print(f"📋 Labels: {', '.join(labels)}")

    result = tagger.classify_image(image_path, labels)

    if result is None:
        print(f"❌ Failed to classify image: {image_path}")
        sys.exit(1)

    # Display results
    print_classify_result(result, labels)

    # Save to file if requested
    if args.output:
        save_single_result(result, args.output)
        print(f"💾 Results saved to: {args.output}")
