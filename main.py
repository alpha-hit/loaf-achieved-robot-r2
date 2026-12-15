#!/usr/bin/env python3
"""Round 2 entry: "Loaf Achieved: It's Sliding, It's Perfect".

Bounty: one picture of a tiny earnest kitchen robot that lost a fight
with a bag of flour -- apron and face dusted white, one glowing eye
squinting with pride, both arms hoisting a hilariously lopsided
sourdough that leans like it might slide off the board. A pairwise
image judge (warm 3D animated film concept artist) ranks character
charm first, comedic timing second, visual clarity third, and the
picture must read at a glance.

Why round 1 failed and what changed: the first entry was a clean,
symmetrical, centred "trophy lift" in an all-warm palette -- pleasant
but generic, and it ranked near the bottom. Round 2 was drafted as
three different concepts:

  A. "The Slide" (generated, rejected). Diagonal tilting board, loaf
     sliding and dripping off the low edge, flour burst frozen around
     a straining robot. Strong action, but the grin read slightly
     manic and the loaf melted like cheese, which muddies "sourdough"
     at thumbnail size.
  B. "Teal triumph" (generated, CHOSEN). Low-angle hero shot against
     a deep teal kitchen wall: the golden loaf is the biggest shape
     in frame and droops off BOTH ends of the board, the robot's big
     teal face sits dead centre with a white flour handprint on its
     forehead, one eye glowing and squinting shut with pride, the
     other wide and hopeful, a crumpled flour-sack chef hat tipping
     off its head, flour footprints trailing across the counter.
     Teal-versus-gold contrast makes it pop against the warm beige
     entries, the face carries the charm, and every brief element --
     flour-dusted face and apron, squinting glowing eye, both arms
     hoisting, sagging lopsided loaf -- reads in one glance.
  C. "Flour ghost" (not generated). Robot so white only its eyes
     show, loaf presented on the counter. Rejected on paper: hiding
     the face throws away the charm the judge weights first.

Delivery: the chosen picture ships as loaf.png (1600x1600). This
program validates it (PNG signature, IHDR size, pinned byte count and
SHA-256) and writes it byte-for-byte as entry.png into
$MAKEFUN_OUTPUT_DIR (or the current directory), chmod 0644, then
re-reads the copy to prove the judged bytes are the reviewed bytes.
Standard library only, no network, deterministic.

Usage: python3 main.py [--out PATH]
"""

import argparse
import hashlib
import os
import struct
import sys

ASSET = "loaf.png"
OUTPUT_NAME = "entry.png"
WIDTH = 1600
HEIGHT = 1600
BYTE_COUNT = 3329773
SHA256 = "30108732ac110e7e11bab969257a825aed7d46521a1c11f5e789661950645aaf"
SIGNATURE = b"\x89PNG\r\n\x1a\n"


def load_picture():
    """Read loaf.png beside this file and check it is the pinned PNG."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ASSET)
    with open(path, "rb") as handle:
        data = handle.read()
    if not data.startswith(SIGNATURE) or data[12:16] != b"IHDR":
        raise ValueError("loaf.png is not a PNG with an IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError(f"loaf.png is {width}x{height}, want {WIDTH}x{HEIGHT}")
    if len(data) != BYTE_COUNT:
        raise ValueError(f"loaf.png is {len(data)} bytes, want {BYTE_COUNT}")
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("loaf.png hash does not match the pinned picture")
    return data


def destination(explicit):
    if explicit:
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return os.path.join(out_dir, OUTPUT_NAME) if out_dir else OUTPUT_NAME


def emit(data, dest):
    # Never overwrite the shipped asset itself if --out points at it.
    asset = os.path.join(os.path.dirname(os.path.abspath(__file__)), ASSET)
    if os.path.abspath(dest) == asset:
        raise ValueError("--out must not overwrite loaf.png")
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    with open(dest, "wb") as handle:
        handle.write(data)
    os.chmod(dest, 0o644)
    with open(dest, "rb") as handle:
        if hashlib.sha256(handle.read()).hexdigest() != SHA256:
            raise ValueError("written entry.png does not match the picture")
    return dest


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the picture as entry.png.")
    parser.add_argument("--out", default=None, help="output path override")
    args = parser.parse_args(argv)
    print(emit(load_picture(), destination(args.out)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
