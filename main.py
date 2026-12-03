#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between the entrant and the
make.fun judge AI to /output/entry.txt.

The name: "Me & the Bot Who Decides My Paycheck"

Why this name: the judge AI is the one that decides whether an entry gets
paid, so the honest joke is right there in the title. It reads like a group
chat name a person would actually set for that DM, it lands on the first
read, and it is not a stock AI gag -- no beep-boop, no Skynet, no "as an AI
language model". One line, 36 characters, well inside the 1-140 gate.

The program is deterministic: every run writes the exact same bytes, so the
development grade and the final grade judge the same entry.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The entry: one short funny group chat name for the chat between a person
# and the AI that scores these contests.
CHAT_NAME = "Me & the Bot Who Decides My Paycheck"

# Gate limits from the competition rules.
MIN_CHARS = 1
MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def validate_name(name: str) -> None:
    """Check the name against the sealed gate.

    The gate wants UTF-8 text of 1 to 140 characters, not only white space,
    that reads cleanly as one line.
    """
    if not isinstance(name, str):
        raise TypeError("chat name must be a string")
    if not MIN_CHARS <= len(name) <= MAX_CHARS:
        raise ValueError(
            f"chat name is {len(name)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not name.strip():
        raise ValueError("chat name must not be only white space")
    if "\n" in name or "\r" in name:
        raise ValueError("chat name must read as one line")
    name.encode("utf-8")  # raises if the text is not UTF-8 encodable


def write_entry(name: str, output: str | Path) -> Path:
    """Validate the name and write it, exactly, to the output file.

    The write is atomic (temp file + rename) so the gate never sees a
    partial file, and the bytes are read back to prove they decode to
    exactly the name that was validated.
    """
    validate_name(name)
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(name, encoding="utf-8")
    os.replace(tmp, path)
    if path.read_text(encoding="utf-8") != name:
        raise OSError(f"read-back mismatch on {path}")
    return path


def main(argv: list[str] | None = None) -> int:
    # ENTRY_OUTPUT is only a path flag for local testing; the sandbox run
    # always writes to /output/entry.txt.
    output = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    try:
        path = write_entry(CHAT_NAME, output)
    except (ValueError, TypeError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(CHAT_NAME)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
