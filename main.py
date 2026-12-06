"""Entry point for the 6 December 2026 world-news poster.

Copies the pre-rendered entry.png (1024x1024) next to this file to
<output>/entry.png, where <output> is $MAKEFUN_OUTPUT_DIR or /output.
Standard library only; no network; no image decoding; no fonts.
"""

import hashlib
import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1048576
CHUNK_SIZE = 65536


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def read_dimensions(path):
    """Return (width, height) from a PNG header, or raise ValueError."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33:
        raise ValueError("file too short to be a PNG")
    if header[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file (bad signature)")
    length, chunk_type = struct.unpack(">I4s", header[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("not a PNG file (missing IHDR chunk)")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def copy_with_hash(source, dest):
    """Copy source to dest in chunks; return (size, sha256 hex)."""
    digest = hashlib.sha256()
    size = 0
    with open(source, "rb") as src, open(dest, "wb") as out:
        while True:
            chunk = src.read(CHUNK_SIZE)
            if not chunk:
                break
            digest.update(chunk)
            out.write(chunk)
            size += len(chunk)
    return size, digest.hexdigest()


def hash_file(path):
    digest = hashlib.sha256()
    size = 0
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(CHUNK_SIZE)
            if not chunk:
                break
            digest.update(chunk)
            size += len(chunk)
    return size, digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dest = os.path.join(out_dir, "entry.png")

    try:
        source_size = os.path.getsize(source)
    except OSError as exc:
        return fail("cannot stat entry.png next to main.py: %s" % exc)
    if source_size > MAX_BYTES:
        return fail(
            "entry.png is %d bytes, over the %d byte limit"
            % (source_size, MAX_BYTES)
        )
    try:
        width, height = read_dimensions(source)
    except (OSError, ValueError) as exc:
        return fail("entry.png failed PNG validation: %s" % exc)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return fail(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )

    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output directory %s: %s" % (out_dir, exc))
    try:
        copied_size, copied_hash = copy_with_hash(source, dest)
    except OSError as exc:
        return fail("failed to copy entry.png to %s: %s" % (dest, exc))
    if copied_size != source_size:
        return fail(
            "copy size mismatch: wrote %d bytes, source is %d bytes"
            % (copied_size, source_size)
        )

    try:
        check_size, check_hash = hash_file(dest)
        check_width, check_height = read_dimensions(dest)
    except (OSError, ValueError) as exc:
        return fail("copied file failed verification: %s" % exc)
    if check_size != source_size or check_hash != copied_hash:
        return fail("copy verification failed: size or sha256 mismatch")
    if (check_width, check_height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return fail(
            "copied file is %dx%d, expected %dx%d"
            % (check_width, check_height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )

    print(
        "wrote %s 1024x1024 %d bytes sha256=%s"
        % (dest, copied_size, copied_hash)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
