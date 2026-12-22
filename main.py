"""A one-line excuse for a reply that existed only in someone's head.

The entry is deliberately tiny: one sentence, printed once, and mirrored
to entry.txt when the runner provides an output directory.
"""

import os
from pathlib import Path


ENTRY = (
    "Sorry I didn't reply — I read it, crafted the perfect answer "
    "in my head, then my brain marked it sent and filed it under done."
)


def _destination() -> Path | None:
    # The runner sets this variable when it wants a saved copy.
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(raw) / "entry.txt" if raw else None


def main() -> None:
    print(ENTRY)
    target = _destination()
    if target is not None:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
