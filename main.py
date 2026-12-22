"""Entry for the forgotten-reply excuse bounty.

Running this module prints the one-liner. When MAKEFUN_OUTPUT_DIR
is set, the same line is also saved as entry.txt in that folder.
"""

import os
from pathlib import Path

# The submitted line, kept exactly as written for the bounty.
ENTRY = "Sorry I didn't reply — I read it, crafted the perfect answer in my head, then my brain marked it sent and filed it under done."


def emit(text):
    """Print text and mirror it to entry.txt when requested."""
    print(text)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        folder = Path(target_dir)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit(ENTRY)
