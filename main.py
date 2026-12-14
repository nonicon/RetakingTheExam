"""Retaking the Exam: a single comic line about oversleeping.

The entry program writes a single excuse to ``entry.txt`` in the output
directory. The line is 109 characters long, inside the 120-character cap.
It uses only the Python standard library and needs no network access.
"""

import os
import sys

# The excuse: a failing sleep score, treated like a failing grade,
# with the obvious remedy of going back to bed for a retake.
EXCUSE = (
    "Sorry I'm late: I woke on time, saw my sleep score was a failing 62, "
    "and went back to bed to retake the exam."
)


def output_directory() -> str:
    """Return the directory the grader expects the entry file in."""
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> int:
    """Write the one-line excuse to ``entry.txt`` and report success."""
    if not 1 <= len(EXCUSE) <= 120:
        raise ValueError("The excuse must be between 1 and 120 characters.")
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise ValueError("The excuse must be one non-empty line.")

    directory = output_directory()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
