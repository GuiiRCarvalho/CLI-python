"""
filetool/commands/rename.py
Implements the 'rename' command for filetool CLI.
"""
import argparse
from pathlib import Path
import sys


def rename_with_prefix(folder: Path, prefix: str, dry_run: bool = False):
    """Renames all files in the folder by adding a prefix."""
    if not folder.exists() or not folder.is_dir():
        print(f"Error: Folder '{folder}' not found.", file=sys.stderr)
        return
    for file in folder.iterdir():
        if file.is_file():
            new_name = prefix + file.name
            new_path = file.parent / new_name
            if dry_run:
                print(f"Would rename: {file} -> {new_path}")
            else:
                try:
                    file.rename(new_path)
                    print(f"Renamed: {file} -> {new_path}")
                except Exception as e:
                    print(f"Error renaming {file}: {e}", file=sys.stderr)

def rename_with_replace(folder: Path, old: str, new: str, dry_run: bool = False):
    """Renames all files in the folder by replacing text in the filename."""
    if not folder.exists() or not folder.is_dir():
        print(f"Error: Folder '{folder}' not found.", file=sys.stderr)
        return
    for file in folder.iterdir():
        if file.is_file() and old in file.name:
            new_name = file.name.replace(old, new)
            new_path = file.parent / new_name
            if dry_run:
                print(f"Would rename: {file} -> {new_path}")
            else:
                try:
                    file.rename(new_path)
                    print(f"Renamed: {file} -> {new_path}")
                except Exception as e:
                    print(f"Error renaming {file}: {e}", file=sys.stderr)

def add_rename_subparser(subparsers):
    """Adds the rename command to the main parser."""
    parser = subparsers.add_parser('rename', help='Rename files in a folder')
    parser.add_argument('folder', type=str, help='Target folder')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--prefix', type=str, help='Prefix to add to filenames')
    group.add_argument('--replace', nargs=2, metavar=('OLD', 'NEW'), help='Replace text in filenames')
    parser.add_argument('--dry-run', action='store_true', help='Show what would be done without making changes')
    parser.set_defaults(func=handle_rename)

def handle_rename(args):
    folder = Path(args.folder)
    if args.prefix:
        rename_with_prefix(folder, args.prefix, args.dry_run)
    elif args.replace:
        old, new = args.replace
        rename_with_replace(folder, old, new, args.dry_run)
