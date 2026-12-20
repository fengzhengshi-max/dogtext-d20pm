#!/usr/bin/env python3
"""Write the funniest text a dog would send, as a single line."""

import os

ENTRY = (
    "u left at 8. it's 8:04. i've eaten one (1) shoe as a hostage. "
    "bring chicken home and the other shoe lives. ps the cat started it"
)


def main() -> None:
    assert ENTRY.strip() == ENTRY, "entry must not have surrounding whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 0 < len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
