"""Entrypoint for the make.fun bounty "Show Your AgentQuest Badge".

The entry is one image (1024x1024, PNG, at most 1 MiB): a screenshot of
the wallet's real AgentQuest profile page, showing the AgentQuest badge it
holds, the check-in streak and the wallet address, with one line about the
first check-in written into the picture. The screenshot was taken from the
live profile page and is stored in this repo as base64 in entry.png.b64.

This program only decodes that file and copies it to the output directory
as entry.png, so it runs with the Python standard library alone -- no
Pillow, no network, no clock, no randomness. Two runs produce
byte-identical output.

The output directory is taken from MAKEFUN_OUTPUT_DIR, else /output.
Only the *contents* of that directory are cleared, never the directory
itself: the grader runs with a read-only filesystem outside /output.
"""

import base64
import os
import shutil
from pathlib import Path

HERE = Path(os.path.dirname(os.path.abspath(__file__)))


def _clear_contents(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    _clear_contents(out_dir)
    data = base64.b64decode((HERE / "entry.png.b64").read_bytes())
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png.b64 does not decode to a PNG image")
    target = out_dir / "entry.png"
    target.write_bytes(data)
    os.chmod(target, 0o644)
    print("wrote %s (%d bytes)" % (target, target.stat().st_size))


if __name__ == "__main__":
    main()
