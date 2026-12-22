# smart-sort

Small zero-dependency Python CLI that organizes files in a directory into subfolders by extension.

## Requirements

- Python 3.10+ (standard library only, no external dependencies)

## Usage

Preview changes without moving anything:

```sh
python smart_sort.py ~/Downloads --dry-run
```

Sort files in place:

```sh
python smart_sort.py ~/Downloads
```

Include dotfiles:

```sh
python smart_sort.py . --include-hidden
```

Undo the last sort in a directory:

```sh
python smart_sort.py ~/Downloads --undo
```

## Categories

- `images` — `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`, `.svg`, `.bmp`, `.ico`
- `videos` — `.mp4`, `.mkv`, `.mov`, `.avi`, `.webm`
- `audio` — `.mp3`, `.wav`, `.flac`, `.m4a`, `.ogg`
- `documents` — `.pdf`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.ppt`, `.pptx`, `.txt`, `.md`, `.csv`
- `archives` — `.zip`, `.rar`, `.7z`, `.tar`, `.gz`, `.bz2`
- `code` — `.py`, `.js`, `.ts`, `.tsx`, `.jsx`, `.html`, `.css`, `.json`, `.yaml`, `.yml`, `.sql`, `.sh`, `.ps1`
- `installers` — `.exe`, `.msi`, `.apk`, `.dmg`, `.deb`, `.rpm`
- `other` — everything else

## Behavior

- Never overwrites existing files; conflicting names get a numeric suffix (`file_1.ext`).
- Skips subdirectories and hidden dotfiles by default.

## Tests

```sh
python -m unittest
```

## License

MIT
