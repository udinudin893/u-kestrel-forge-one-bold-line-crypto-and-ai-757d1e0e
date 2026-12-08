#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt.

The line: an AI agent earns its first $1 million in crypto with no human
ever touching its keys. It names a concrete outcome (a first $1M earned
by an agent), a mechanism (an autonomous agent holding and spending
crypto on its own), and a checkable condition (no human key handling),
all inside 2027. Bold, specific, and verifiable on-chain.
"""

import os

PREDICTION = (
    "In 2027, an AI agent will earn its first $1 million in crypto "
    "without any human ever touching its keys."
)


def main() -> None:
    output_path = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
