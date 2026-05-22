"""
filetool/commands/report.py
Implements the 'report' command for filetool CLI.
"""
import argparse
from pathlib import Path
import csv
import sys
from datetime import datetime

def generate_report(folder: Path, output: Path):
    """Generates a CSV report with name, extension, size, and modification date for each file."""
    if not folder.exists() or not folder.is_dir():
        print(f"Error: Folder '{folder}' not found.", file=sys.stderr)
        return
    files = [f for f in folder.iterdir() if f.is_file()]
    try:
        with open(output, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['name', 'extension', 'size_bytes', 'modified'])
            for file in files:
                name = file.name
                ext = file.suffix
                size = file.stat().st_size
                mtime = datetime.fromtimestamp(file.stat().st_mtime).isoformat()
                writer.writerow([name, ext, size, mtime])
        print(f"Report written to {output}")
    except Exception as e:
        print(f"Error writing report: {e}", file=sys.stderr)

def add_report_subparser(subparsers):
    """Adds the report command to the main parser."""
    parser = subparsers.add_parser('report', help='Generate CSV report of files in a folder')
    parser.add_argument('folder', type=str, help='Target folder')
    parser.add_argument('--output', type=str, required=True, help='Output CSV file')
    parser.set_defaults(func=handle_report)

def handle_report(args):
    folder = Path(args.folder)
    output = Path(args.output)
    generate_report(folder, output)
