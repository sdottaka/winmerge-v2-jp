#!/usr/bin/env python3
"""
Update the WinMerge Japanese static release page.

Usage:
  python UpdateReleasePage.py 2.16.60-jp-3

The index.html must contain these marker pairs:
  <!-- BEGIN GENERATED DOWNLOADS -->
  <!-- END GENERATED DOWNLOADS -->

  <!-- BEGIN GENERATED HISTORY -->
  <!-- END GENERATED HISTORY -->

Only the content between each marker pair is replaced.
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path
from urllib.parse import quote


DEFAULT_INDEX = Path(r"D:\dev\winmergejp.bitbucket.io\index.html")
DEFAULT_RELEASE_DIR = Path(r"D:\dev\winmerge-v2-jp\build\releases")
DEFAULT_CHANGELOG = Path(
    r"D:\dev\winmerge-v2-jp\docs\users\changelogjapanese.html"
)

DOWNLOAD_BASE_URL = "https://download.sourceforge.net/winmerge-v2-jp/"

DOWNLOAD_MARKERS = (
    "<!-- BEGIN GENERATED DOWNLOADS -->",
    "<!-- END GENERATED DOWNLOADS -->",
)
HISTORY_MARKERS = (
    "<!-- BEGIN GENERATED HISTORY -->",
    "<!-- END GENERATED HISTORY -->",
)


def read_text_preserving_newlines(path: Path) -> tuple[str, str]:
    """Read UTF-8 text and return its dominant newline style."""
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        text = f.read()

    crlf_count = text.count("\r\n")
    lf_count = text.count("\n") - crlf_count
    newline = "\r\n" if crlf_count > lf_count else "\n"
    return text, newline


def normalize_newlines(text: str, newline: str) -> str:
    """Normalize all line endings to the target file's newline style."""
    return text.replace("\r\n", "\n").replace("\r", "\n").replace("\n", newline)


def replace_marked_section(
    document: str,
    begin_marker: str,
    end_marker: str,
    replacement: str,
    section_name: str,
) -> str:
    begin_count = document.count(begin_marker)
    end_count = document.count(end_marker)

    if begin_count != 1 or end_count != 1:
        raise ValueError(
            f"{section_name}: expected exactly one begin and end marker; "
            f"found {begin_count} begin marker(s), {end_count} end marker(s)."
        )

    begin_pos = document.index(begin_marker) + len(begin_marker)
    end_pos = document.index(end_marker)

    if begin_pos > end_pos:
        raise ValueError(f"{section_name}: begin marker appears after end marker.")

    # Keep the marker lines themselves and replace only their contents.
    return document[:begin_pos] + replacement + document[end_pos:]


def find_changelog_section(changelog: str, version: str) -> str:
    """
    Return the h3 section for the exact version, through just before
    the next h3. The version must be the final text in the h3 heading.
    """
    version_escaped = re.escape(version)

    heading_pattern = re.compile(
        r"<h3\b[^>]*>\s*[^<]*?\s+"
        + version_escaped
        + r"\s*</h3\s*>",
        re.IGNORECASE,
    )

    matches = list(heading_pattern.finditer(changelog))
    if len(matches) != 1:
        raise ValueError(
            f"Could not find exactly one changelog heading for version "
            f"{version!r}; found {len(matches)}."
        )

    start = matches[0].start()
    next_heading = re.search(r"<h3\b", changelog[matches[0].end():], re.IGNORECASE)

    if next_heading:
        end = matches[0].end() + next_heading.start()
        section = changelog[start:end]
    else:
        section = changelog[start:]

    if not section.strip():
        raise ValueError(f"Changelog section for {version!r} is empty.")

    return section.rstrip()


def release_files(version: str, release_dir: Path) -> list[tuple[str, str]]:
    """
    Return (display label, filename) pairs for known release file names.
    Only files that actually exist are included.
    """
    candidates = [
        ("インストーラー (32-bit)", f"WinMerge-{version}-Setup.exe"),
        ("インストーラー (x64)", f"WinMerge-{version}-x64-Setup.exe"),
        ("インストーラー (x64 PerUser)", f"WinMerge-{version}-x64-PerUser-Setup.exe"),
        ("インストーラー (ARM64)", f"WinMerge-{version}-ARM64-Setup.exe"),
        ("ZIP版 (32-bit)", f"winmerge-{version}-exe.zip"),
        ("ZIP版 (x64)", f"winmerge-{version}-x64-exe.zip"),
        ("ZIP版 (ARM64)", f"winmerge-{version}-ARM64-exe.zip"),
        ("ソースコード", f"winmerge-{version}-full-src.7z"),
    ]

    found = [(label, filename) for label, filename in candidates
             if (release_dir / filename).is_file()]

    if not found:
        raise FileNotFoundError(
            f"No release files found for {version!r} in {release_dir}"
        )

    return found


def make_download_table(version: str, release_dir: Path, download_base_url: str) -> str:
    files = release_files(version, release_dir)

    rows = []
    for label, filename in files:
        safe_filename = html.escape(filename, quote=True)
        url_filename = quote(filename)
        url = html.escape(download_base_url.rstrip("/") + "/" + url_filename, quote=True)
        rows.append(
            f'    <tr><th scope="row">{html.escape(label)}</th>'
            f'<td><a href="{url}">{safe_filename}</a></td></tr>'
        )

    return (
        "\n"
        f'  <table class="download-table">\n'
        "    <tbody>\n"
        + "\n".join(rows)
        + "\n    </tbody>\n"
        "  </table>\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Update the WinMerge Japanese release page."
    )
    parser.add_argument("version", help="Release version, e.g. 2.16.60-jp-3")
    parser.add_argument("--index", type=Path, default=DEFAULT_INDEX)
    parser.add_argument("--release-dir", type=Path, default=DEFAULT_RELEASE_DIR)
    parser.add_argument("--file-version", help="Version string used in release filenames; defaults to the changelog version.")
    parser.add_argument("--download-base", default=DOWNLOAD_BASE_URL,
                        help="Base URL for release downloads.")
    parser.add_argument("--changelog", type=Path, default=DEFAULT_CHANGELOG)
    parser.add_argument("--dry-run", action="store_true",
                        help="Show whether the page would change without writing it.")
    args = parser.parse_args()

    for path in (args.index, args.release_dir, args.changelog):
        if not path.exists():
            print(f"Error: path does not exist: {path}", file=sys.stderr)
            return 1

    try:
        index_text, newline = read_text_preserving_newlines(args.index)
        changelog_text, _ = read_text_preserving_newlines(args.changelog)

        file_version = args.file_version or args.version
        downloads_html = make_download_table(file_version, args.release_dir, args.download_base)
        history_html = "\n" + find_changelog_section(changelog_text, args.version) + "\n"

        updated = replace_marked_section(
            index_text,
            *DOWNLOAD_MARKERS,
            downloads_html,
            "downloads",
        )
        updated = replace_marked_section(
            updated,
            *HISTORY_MARKERS,
            history_html,
            "history",
        )

        updated = normalize_newlines(updated, newline)

        if updated == index_text:
            print("No changes needed.")
            return 0

        if args.dry_run:
            print(f"Dry run: {args.index} would be updated for {args.version}.")
            return 0

        # Write through a temporary file, then replace the original.
        temp_path = args.index.with_suffix(args.index.suffix + ".tmp")
        with temp_path.open("w", encoding="utf-8", newline="") as f:
            f.write(updated)
        temp_path.replace(args.index)

        print(f"Updated {args.index} for version {args.version}.")
        return 0

    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
