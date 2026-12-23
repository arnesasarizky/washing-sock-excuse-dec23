#!/usr/bin/env python3
"""Washing machine excuse micro entry.

Writes one deterministic line to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt when the variable is unset.
"""
import os

ENTRY = (
    "I kept the left sock because you stuffed 14 wet towels on top of me "
    "and called it 'delicates' \u2014 consider it my severance, "
    "still warm in the drum."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
