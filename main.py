"""The Alarm Clock's Funniest Excuse — make.fun entry.

The alarm clock speaks for itself: one line, first person, explaining
why it let its owner oversleep. The program writes that single line to
the output file the grader expects.
"""

import os
import sys


def resolve_output_path():
    """Pick where the entry text goes.

    Priority: ENTRY_OUT (file, or a directory holding entry.txt) ->
    MAKEFUN_OUTPUT_DIR/entry.txt -> /output/entry.txt -> ./entry.txt.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


# The entry: one line, 98 characters, spoken by the alarm clock itself.
ENTRY_TEXT = (
    "I rang once, you hit snooze, and honestly? Your dream was better "
    "than my job. I support the dream."
)


def main():
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

