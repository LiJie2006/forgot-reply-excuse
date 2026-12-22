"""One-line excuse for forgetting to reply.

Running this module prints the entry and, when requested by the
scoring environment, also stores it in a plain text file.
"""

import os


ENTRY = (
    "Sorry I didn't reply — I read it, crafted the perfect answer in my head, "
    "then my brain marked it sent and filed it under done."
)


def emit() -> None:
    # Print the excuse exactly as written, with no extra framing.
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = os.path.join(output_dir, "entry.txt")
        with open(destination, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    emit()
