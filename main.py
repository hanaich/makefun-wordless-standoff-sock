#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Writes the entry picture to /output/entry.png (falling back to a local
output/entry.png when /output is not writable). The picture itself ships
in this repository as entry.png; this program validates it against the
competition gate before copying it out, so a bad edit fails locally
instead of at the sealed scorer.

Gate: a whole PNG, at most 1 MiB (1,048,576 bytes), 1024 by 1024 pixels.
"""

import hashlib
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576
EXPECTED = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate(data: bytes) -> tuple[int, int]:
    """Return (width, height) if data passes the gate, else raise."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG")
    # IHDR is the first chunk: length(4) + type(4) + width(4) + height(4).
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED:
        raise ValueError(f"entry.png is {width}x{height}, gate wants 1024x1024")
    if b"IEND" not in data[-32:]:
        raise ValueError("entry.png looks truncated (no IEND)")
    return width, height


def output_path() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-probe"
        probe.write_bytes(b"")
        probe.unlink()
        return preferred / "entry.png"
    except OSError:
        fallback = HERE / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.png"


def main() -> int:
    data = SOURCE.read_bytes()
    width, height = validate(data)
    dest = output_path()
    shutil.copyfile(SOURCE, dest)
    # The copy must be byte-identical to the validated source: the judge
    # sees exactly the picture that passed the gate above, every run.
    written = dest.read_bytes()
    if written != data:
        raise ValueError("written entry.png differs from the validated source")
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {dest} ({width}x{height}, {len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
