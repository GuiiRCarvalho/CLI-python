"""
filetool/commands/organize.py
Implements the 'organize' command for filetool CLI.
"""
import argparse
from pathlib import Path
import shutil
import sys

def organize_by_extension(folder: Path, dry_run: bool = False):
    """Moves files into subfolders by extension (e.g., /images, /documents, /videos)."""
    if not folder.exists() or not folder.is_dir():
        print(f"Error: Folder '{folder}' not found.", file=sys.stderr)
        return
    ext_map = {
        '.jpg': 'images', '.jpeg': 'images', '.png': 'images', '.gif': 'images',
        '.pdf': 'documents', '.docx': 'documents', '.doc': 'documents', '.txt': 'documents',
        '.mp4': 'videos', '.avi': 'videos', '.mov': 'videos', '.mkv': 'videos',
    }
    for file in folder.iterdir():
        if file.is_file():
            ext = file.suffix.lower()
            subfolder = ext_map.get(ext, ext[1:] if ext else 'other')
            target_dir = folder / subfolder
            target_path = target_dir / file.name
            if dry_run:
                print(f"Would move: {file} -> {target_path}")
            else:
                try:
                    target_dir.mkdir(exist_ok=True)
                    shutil.move(str(file), str(target_path))
                    print(f"Moved: {file} -> {target_path}")
                except Exception as e:
                    print(f"Error moving {file}: {e}", file=sys.stderr)

def add_organize_subparser(subparsers):
    """Adds the organize command to the main parser."""
    parser = subparsers.add_parser('organize', help='Organize files into subfolders by extension')
    parser.add_argument('folder', type=str, help='Target folder')
    parser.add_argument('--dry-run', action='store_true', help='Show what would be done without making changes')
    parser.set_defaults(func=handle_organize)

def handle_organize(args):
    folder = Path(args.folder)
    organize_by_extension(folder, args.dry_run)
