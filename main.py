"""Emit the four-line game pitch to the output directory.

The entry text lives in entry.txt next to this script. This program
transfers that file's bytes, untouched, into the directory named by
MAKEFUN_OUTPUT_DIR (falling back to /output), so the finished entry
appears as entry.txt in the output folder.
"""

import os
from pathlib import Path


def locate_source() -> Path:
    """Return the path of the entry text beside this script."""
    return Path(__file__).resolve().parent / "entry.txt"


def destination_folder() -> Path:
    """Return the output directory from the environment, or /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(configured)


def publish() -> None:
    """Copy the entry bytes into the output directory as entry.txt.

    Fail fast when the entry breaks the sealed scorer's gate (RULES.txt:
    exactly 4 lines, 1 to 800 characters, not only white space).
    """
    payload = locate_source().read_bytes()
    text = payload.decode("utf-8")
    body = text[:-1] if text.endswith("\n") else text
    lines = body.split("\n")
    if not 1 <= len(body) <= 800 or len(lines) != 4 or not all(l.strip() for l in lines):
        raise SystemExit("entry fails the 4-line 800-char gate")
    target_dir = destination_folder()
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / "entry.txt"
    target_path.write_bytes(payload)


if __name__ == "__main__":
    publish()
