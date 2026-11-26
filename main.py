"""Deliver the 25 November 2026 front page.

This entry is one finished picture: ``entry.png`` lives beside this
script.  Running the script drops an exact copy of that picture into the
folder named by ``MAKEFUN_OUTPUT_DIR`` (``/output`` when nothing is set),
so the runner can find it in a known place.  The picture itself is left
untouched.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path


def _picture_file() -> Path:
    """The shipped picture, sitting next to this script."""
    return Path(__file__).resolve().parent / "entry.png"


def _target_folder() -> Path:
    """The folder the copy goes to, from the environment or by default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    picture = _picture_file()
    if not picture.is_file():
        print(f"no entry picture at {picture}", file=sys.stderr)
        return 1

    folder = _target_folder()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / picture.name
    payload = picture.read_bytes()
    destination.write_bytes(payload)
    if destination.stat().st_size != len(payload):
        print(f"copy came out short: {destination}", file=sys.stderr)
        return 1
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
