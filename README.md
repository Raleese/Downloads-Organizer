# Downloads Organizer

A small Python script that organizes files in your Downloads folder into
category folders based on their file extensions.

## Requirements

- Python 3.9 or newer
- No third-party packages

## Usage

1. Edit `config.json` if you want to change the categories or supported file
	 extensions.
2. Run the script:

```bash
python organizer.py
```

The script uses the current user's Downloads folder by default. For example,
on Windows this is usually `C:\Users\YourName\Downloads`.

## How It Works

- Files are moved into folders such as `Images`, `Documents`, `Audio`, and
	`Video`.
- Files with an extension that is not listed in `config.json` are moved to
	`Other`.
- File extensions are matched case-insensitively.
- Compound extensions such as `.tar.gz` are supported when added to the config.
- Files in subfolders are not changed.
- If a file with the same name already exists in the destination folder, it is
	skipped instead of overwritten.

The script moves files rather than copying or deleting them. Review the
configuration before running it and keep backups of important files.

## Configuration

`config.json` maps folder names to lists of extensions:

```json
{
	"Images": [".jpg", ".png"],
	"Documents": [".pdf", ".docx"]
}
```

Extensions may include or omit the leading dot. The extension is normalized
when the configuration is loaded.
