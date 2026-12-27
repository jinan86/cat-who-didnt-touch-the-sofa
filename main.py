#!/usr/bin/env python3
"""Write the entry image: the cat who definitely didn't touch the sofa.

Copies the bundled PNG next to this file to /output/entry.png.
"""

import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
DESTINATION = Path("/output/entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def find_source() -> Path:
    for candidate in (HERE / "entry.png", Path.cwd() / "entry.png"):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("entry.png not found next to main.py or in cwd")


def validate_png(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the {MAX_BYTES} limit")
    if not data.startswith(PNG_SIGNATURE) or data[12:16] != b"IHDR":
        raise ValueError("bundled image is not a valid PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"image is {width}x{height}, over {MAX_SIDE}x{MAX_SIDE}")
    return width, height


def main() -> None:
    source = find_source()
    width, height = validate_png(source)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, DESTINATION)
    size = DESTINATION.stat().st_size
    print(f"wrote {DESTINATION} ({width}x{height}, {size} bytes)")


if __name__ == "__main__":
    main()
