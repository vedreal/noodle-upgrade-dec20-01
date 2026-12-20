#!/usr/bin/env python3
"""Write the single-sentence entry for One Packet, One Genius Upgrade."""

import os

ENTRY = (
    "Whisk one egg yolk into the steaming broth in your bowl, turning thin "
    "soup silky, golden and savory so it clings to every springy strand "
    "like restaurant ramen."
)


def validate(entry: str) -> None:
    """Enforce the gate: one English sentence of 1 to 180 characters."""
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
