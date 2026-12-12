"""Write the one-line make.fun bounty entry."""

import os
from pathlib import Path

REVIEW = "★★★★☆ Would live here again. He talks to the vacuum like a coworker, apologizes to me for rain, and still thinks hiding the pill in cheese is a secret between us."


def validate(review: str) -> None:
    if not 1 <= len(review) <= 199:
        raise ValueError("The review must contain 1–199 characters.")


def write_entry(review: str) -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).absolute()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(review + "\n", encoding="utf-8", newline="\n")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    validate(REVIEW)
    write_entry(REVIEW)
