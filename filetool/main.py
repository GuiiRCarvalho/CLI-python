"""
filetool/main.py
Main entry point for the filetool CLI.
"""
import argparse
import sys
from filetool.commands.rename import add_rename_subparser
from filetool.commands.report import add_report_subparser
from filetool.commands.organize import add_organize_subparser
from filetool.commands.clean import add_clean_subparser

def main():
    parser = argparse.ArgumentParser(
        prog='filetool',
        description='Automate common file management tasks.'
    )
    subparsers = parser.add_subparsers(dest='command', required=True)

    # Register subcommands
    add_rename_subparser(subparsers)
    add_report_subparser(subparsers)
    add_organize_subparser(subparsers)
    add_clean_subparser(subparsers)

    args = parser.parse_args()
    if hasattr(args, 'func'):
        try:
            args.func(args)
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
