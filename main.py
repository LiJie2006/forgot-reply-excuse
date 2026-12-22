"""One-line entry for the make.fun bounty: Funniest One-Line Excuse for Forgetting to Reply."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I didn't reply — I read it, crafted the perfect answer in my head, "
    "then my brain marked it sent and filed it under done."
)


def save_copy(output_dir: str) -> None:
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    # Print the entry, and also save it when an output directory is provided.
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        save_copy(output_dir)


if __name__ == "__main__":
    main()
