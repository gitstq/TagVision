"""
Command dispatcher - routes CLI commands to appropriate handlers.
"""

import sys
import os


def execute_command(args):
    """Execute the specified CLI command."""
    command = args.command

    try:
        if command == "tag":
            from .commands.tag_cmd import handle_tag
            handle_tag(args)
        elif command == "batch":
            from .commands.batch_cmd import handle_batch
            handle_batch(args)
        elif command == "classify":
            from .commands.classify_cmd import handle_classify
            handle_classify(args)
        elif command == "export":
            from .commands.export_cmd import handle_export
            handle_export(args)
        elif command == "config":
            from .commands.config_cmd import handle_config
            handle_config(args)
        elif command == "download-model":
            from .commands.download_cmd import handle_download
            handle_download(args)
        else:
            print(f"❌ Unknown command: {command}")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n⚠️ Operation cancelled by user.")
        sys.exit(130)
    except Exception as e:
        print(f"❌ Error: {e}")
        if hasattr(args, 'verbose') and args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)
