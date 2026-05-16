"""
Batch command - Batch tag all images in a directory.
"""

import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def handle_batch(args):
    """Handle the 'batch' command."""
    from ..engine.tagger import ImageTagger
    from ..engine.config import TagVisionConfig
    from ..utils.display import print_banner, print_batch_progress, print_batch_summary
    from ..utils.export import save_batch_results
    from ..utils.files import find_images

    print_banner()

    directory = args.directory

    # Validate directory
    if not os.path.exists(directory):
        print(f"❌ Directory not found: {directory}")
        sys.exit(1)

    if not os.path.isdir(directory):
        print(f"❌ Not a directory: {directory}")
        sys.exit(1)

    # Parse extensions
    extensions = [ext.strip().lower() for ext in args.extensions.split(",")]

    # Find images
    images = find_images(directory, extensions=extensions, recursive=args.recursive)

    if not images:
        print(f"❌ No images found in: {directory}")
        sys.exit(1)

    print(f"📁 Found {len(images)} image(s) in: {directory}")
    if args.recursive:
        print(f"🔄 Recursive mode enabled")

    # Initialize config and tagger
    config = TagVisionConfig()
    config.set("language", args.lang)
    config.set("top_k", args.top_k)
    config.set("threshold", args.threshold)

    if args.verbose:
        print(f"🔍 Loading model...")
        start_time = time.time()

    tagger = ImageTagger(config)

    if args.verbose:
        elapsed = time.time() - start_time
        print(f"✅ Model loaded in {elapsed:.2f}s")

    # Process images
    results = []
    errors = []
    start_time = time.time()

    for idx, image_path in enumerate(images):
        if not args.quiet:
            print_batch_progress(idx + 1, len(images), os.path.basename(image_path))

        try:
            result = tagger.tag_image(image_path)
            if result:
                results.append(result)
            else:
                errors.append((image_path, "Failed to analyze"))
        except Exception as e:
            errors.append((image_path, str(e)))

    elapsed = time.time() - start_time

    # Print summary
    if not args.quiet:
        print_batch_summary(results, errors, elapsed)

    # Save results
    output_path = args.output
    if not output_path:
        ext = args.format
        output_path = f"tagvision_results.{ext}"

    save_batch_results(results, output_path, fmt=args.format)
    print(f"💾 Results saved to: {output_path}")

    if errors:
        print(f"\n⚠️ {len(errors)} image(s) failed to process")
        if args.verbose:
            for path, err in errors:
                print(f"   - {os.path.basename(path)}: {err}")
