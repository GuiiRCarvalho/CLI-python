"""
filetool/commands/clean.py
Implements the 'clean' command for filetool CLI.
"""
import argparse
from pathlib import Path
import sys

def clean_by_extension(folder: Path, extensions: list, dry_run: bool = False):
    """Deletes files by extension in the folder."""
    if not folder.exists() or not folder.is_dir():
        print(f"Error: Folder '{folder}' not found.", file=sys.stderr)
        return
    for file in folder.iterdir():
        if file.is_file() and file.suffix in extensions:
            if dry_run:
                print(f"Would delete: {file}")
            else:
                try:
                    file.unlink()
                    print(f"Deleted: {file}")
                except Exception as e:
                    print(f"Error deleting {file}: {e}", file=sys.stderr)

def add_clean_subparser(subparsers):
    """Adds the clean command to the main parser."""
    parser = subparsers.add_parser('clean', help='Delete files by extension')
    parser.add_argument('folder', type=str, help='Target folder')
    parser.add_argument('--ext', nargs='+', required=True, help='Extensions to delete (e.g., .log .tmp)')
    parser.add_argument('--dry-run', action='store_true', help='Show what would be done without making changes')
    parser.set_defaults(func=handle_clean)

def handle_clean(args):
    folder = Path(args.folder)
    extensions = args.ext
    clean_by_extension(folder, extensions, args.dry_run)
