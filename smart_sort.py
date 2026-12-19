#!/usr/bin/env python3
"""Organize files in a directory into category subfolders by extension."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

CATEGORIES: dict[str, set[str]] = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp", ".ico"},
    "videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "audio": {".mp3", ".wav", ".flac", ".m4a", ".ogg"},
    "documents": {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".md", ".csv"},
    "archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"},
    "code": {".py", ".js", ".ts", ".tsx", ".jsx", ".html", ".css", ".json", ".yaml", ".yml", ".sql", ".sh", ".ps1"},
    "installers": {".exe", ".msi", ".apk", ".dmg", ".deb", ".rpm"},
}


def category_for(path: Path) -> str:
    ext = path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "other"


def unique_destination(dest: Path) -> Path:
    if not dest.exists():
        return dest
    counter = 1
    while True:
        candidate = dest.with_name(f"{dest.stem}_{counter}{dest.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def sort_directory(target: Path, dry_run: bool = False, include_hidden: bool = False) -> list[tuple[Path, Path]]:
    if not target.is_dir():
        raise NotADirectoryError(f"Not a directory: {target}")

    moves: list[tuple[Path, Path]] = []
    for entry in sorted(target.iterdir()):
        if not entry.is_file():
            continue
        if not include_hidden and entry.name.startswith("."):
            continue

        dest_dir = target / category_for(entry)
        dest_path = unique_destination(dest_dir / entry.name)
        moves.append((entry, dest_path))

        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(entry), str(dest_path))

    return moves


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="smart-sort",
        description="Sort files in a directory into subfolders by file type.",
    )
    parser.add_argument("path", nargs="?", default=".", help="Directory to sort (default: current directory)")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without moving files")
    parser.add_argument("--include-hidden", action="store_true", help="Also sort dotfiles")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    target = Path(args.path).expanduser().resolve()

    try:
        moves = sort_directory(target, dry_run=args.dry_run, include_hidden=args.include_hidden)
    except NotADirectoryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if not moves:
        print("Nothing to sort.")
        return 0

    prefix = "[dry-run] " if args.dry_run else ""
    for src, dst in moves:
        print(f"{prefix}{src.name} -> {dst.parent.name}/{dst.name}")

    verb = "Would move" if args.dry_run else "Moved"
    print(f"{verb} {len(moves)} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
