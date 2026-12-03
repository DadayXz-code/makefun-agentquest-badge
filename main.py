"""Rebuild the AgentQuest badge screenshot from its bundled base64 text.

The entry ships one screenshot as a single line of base64 in
``entry.png.b64``, stored next to this script. Running this program
decodes that line back into the original 1024x1024 PNG and writes it
as ``entry.png`` into the output directory, so the grader can inspect
the image without any network access or command-line arguments.
"""

import base64
import os
from pathlib import Path

# A genuine PNG always begins with these eight bytes.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def load_png_bytes(script_dir: Path) -> bytes:
    """Decode the base64 screenshot stored beside this script."""
    encoded_path = script_dir / "entry.png.b64"
    encoded = encoded_path.read_text(encoding="utf-8").strip()
    return base64.b64decode(encoded)


def save_png(png_bytes: bytes, out_dir: Path) -> Path:
    """Write the PNG bytes to ``entry.png`` inside ``out_dir``."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(png_bytes)
    return target

def main() -> None:
    script_dir = Path(__file__).resolve().parent
    png_bytes = load_png_bytes(script_dir)

    if not png_bytes.startswith(PNG_MAGIC):
        raise ValueError("decoded data does not start with the PNG signature")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    target = save_png(png_bytes, out_dir)
    print(f"wrote {target} ({len(png_bytes)} bytes)")


if __name__ == "__main__":
    main()
