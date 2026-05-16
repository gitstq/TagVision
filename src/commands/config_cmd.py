"""
Config command - Manage TagVision configuration.
"""

import os
import sys
import json


def handle_config(args):
    """Handle the 'config' command."""
    from ..engine.config import TagVisionConfig
    from ..utils.display import print_banner

    print_banner()

    config = TagVisionConfig()

    if args.reset:
        config.reset()
        print("✅ Configuration reset to defaults")
        return

    if args.show:
        print("⚙️ Current Configuration:")
        print(f"   Model Path:      {config.get('model_path')}")
        print(f"   Default Language: {config.get('language')}")
        print(f"   Default Top-K:    {config.get('top_k')}")
        print(f"   Threshold:        {config.get('threshold')}")
        print(f"   Config File:      {config.config_path}")
        return

    # Set configuration values
    changed = False

    if args.model_path:
        config.set("model_path", args.model_path)
        print(f"✅ Model path set to: {args.model_path}")
        changed = True

    if args.default_lang:
        config.set("language", args.default_lang)
        print(f"✅ Default language set to: {args.default_lang}")
        changed = True

    if args.default_top_k:
        config.set("top_k", args.default_top_k)
        print(f"✅ Default top-k set to: {args.default_top_k}")
        changed = True

    if not changed:
        print("ℹ️ No changes specified. Use --show to view current config.")
