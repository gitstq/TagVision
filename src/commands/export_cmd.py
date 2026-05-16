"""
Export command - Export tagging results in various formats.
"""

import os
import sys
import glob
import json


def handle_export(args):
    """Handle the 'export' command."""
    from ..utils.display import print_banner
    from ..utils.export import save_batch_results

    print_banner()

    directory = args.directory

    if not os.path.exists(directory):
        print(f"❌ Directory not found: {directory}")
        sys.exit(1)

    # Find existing tagvision result files
    pattern = os.path.join(directory, "**", ".tagvision.json") if args.recursive else os.path.join(directory, ".tagvision.json")
    result_files = glob.glob(pattern, recursive=True)

    if not result_files:
        print(f"❌ No tagging results found in: {directory}")
        print(f"   Run 'tagvision batch {directory}' first to generate results.")
        sys.exit(1)

    # Load all results
    all_results = []
    for rf in result_files:
        try:
            with open(rf, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    all_results.append(data)
                elif isinstance(data, list):
                    all_results.extend(data)
        except Exception as e:
            print(f"⚠️ Failed to read: {rf} ({e})")

    if not all_results:
        print(f"❌ No valid results found")
        sys.exit(1)

    print(f"📊 Loaded {len(all_results)} result(s)")

    # Export
    output_path = args.output
    if not output_path:
        output_path = f"tagvision_export.{args.format}"

    save_batch_results(all_results, output_path, fmt=args.format)
    print(f"💾 Exported to: {output_path}")
