# filetool

A professional CLI tool for automating common file management tasks.

## Features
- Rename files with prefix or replace text
- Generate CSV reports of files
- Organize files into subfolders by extension
- Clean (delete) files by extension
- All destructive commands support `--dry-run`

## Installation

Clone the repository and install the requirements (Python 3.8+ required):

```bash
git clone <repo-url>
cd CLI-python
pip install .
```

Or run directly with Python:

```bash
python -m filetool.main <command> [options]
```

## Usage

```
filetool <command> [options]
```

### Rename files with prefix

```
filetool rename <folder> --prefix <text> [--dry-run]
```

Example:

```
filetool rename ./myfolder --prefix IMG_ --dry-run
```

### Rename files by replacing text

```
filetool rename <folder> --replace <old> <new> [--dry-run]
```

Example:

```
filetool rename ./myfolder --replace foo bar
```

### Generate CSV report

```
filetool report <folder> --output report.csv
```

Example:

```
filetool report ./myfolder --output files.csv
```

### Organize files by extension

```
filetool organize <folder> [--dry-run]
```

Example:

```
filetool organize ./downloads
```

### Clean files by extension

```
filetool clean <folder> --ext .log .tmp [--dry-run]
```

Example:

```
filetool clean ./logs --ext .log .tmp --dry-run
```

## Error Handling

- Handles missing folders, permission errors, and files in use.
- Use `--dry-run` to preview actions before making changes.

## Project Structure

```
filetool/
  main.py
  commands/
    __init__.py
    rename.py
    report.py
    organize.py
    clean.py
README.md
```

## License

MIT License
