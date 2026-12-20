# SPDX-License-Identifier: MIT
"""One Packet, One Genius Upgrade: write the entry sentence."""

import os
from pathlib import Path

SENTENCE = (
    "Whisk the seasoning packet into 1 egg yolk and 15g Kewpie mayo, "
    "then stream in 80ml boiling noodle water: the emulsion turns thin "
    "broth into silky, glossy, clinging tonkotsu gold."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
