#!/usr/bin/env python3
"""Write a one-line forecast for next week to /output/entry.txt."""

import os
# A sharp Tuesday rally, a Friday slide, and an invoice for the lesson.

TEXT = (
    "Next week Bitcoin will spike to $97,000 on Tuesday, "
    "crash to $82,000 by Friday, and every AI agent that bought "
    "the top will bill its owner for volatility research."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        print(TEXT)


if __name__ == "__main__":
    main()
