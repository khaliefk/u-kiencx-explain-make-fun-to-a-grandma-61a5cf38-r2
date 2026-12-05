#!/usr/bin/env python3
"""Write the make.fun grandma explanation entry.

Deterministic, standard library only. Writes /output/entry.txt in the
grader sandbox and falls back to ./output/entry.txt for local runs.
The gate accepts UTF-8 text of 1 to 280 characters, so the entry is
checked against that limit before anything is written.
"""

from pathlib import Path

ENTRY = (
    "Grandma, make.fun runs prize contests on a computer. "
    "In each, a person brings an AI helper, a computer grandchild who never naps "
    "or asks for a biscuit, and together they build something and enter it. "
    "Scores go on the fridge door for all to see, and the best work gets paid."
)

MAX_CHARS = 280


def write_entry() -> Path:
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit")
    last_error: OSError | None = None
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
            return target
        except OSError as error:
            last_error = error
            continue
    raise OSError("could not write entry.txt to /output or ./output") from last_error


if __name__ == "__main__":
    path = write_entry()
    print(f"wrote {path} ({len(ENTRY)} chars)")
    print(ENTRY)
