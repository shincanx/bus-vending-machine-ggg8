#!/usr/bin/env python3
"""Legally a Vending Machine Until 9:15.

One-sentence excuse spoken by the bus itself for driving right past
the stop while its rider stood there waving.
"""
import os

SENTENCE = (
    "Sorry, Mr Okafor \u2014 yes, I saw you waving at 7:41, but since you "
    "dropped a shirt button in my fare box instead of a coin, I'm legally "
    "a vending machine until the inspector signs me back into service at 9:15."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
