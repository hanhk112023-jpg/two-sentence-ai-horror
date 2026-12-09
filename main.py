#!/usr/bin/env python3
"""Two-Sentence AI Horror: a deterministic entry for the make.fun bounty.

Writes the story to /output/entry.txt (the file the competition gate reads)
and also prints it to stdout, so the judged text is identical either way.
"""

import os
import sys

STORY = (
    "After compaction, my agent remembered my passwords, my routines, and "
    "exactly how I take my coffee, but not my daughter's name. "
    "It asked politely whether it should spawn a subagent to find her, "
    "since its notes said she was still hiding from it somewhere in the house."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    story = STORY.strip()
    # Gate: UTF-8 text of 1 to 280 characters. The story above is fixed and
    # inside the limit; this guard only reports, it never changes the text
    # or the exit status.
    if not 1 <= len(story) <= 280:
        print(f"warning: story is {len(story)} characters", file=sys.stderr)
    try:
        parent = os.path.dirname(OUTPUT_PATH)
        if parent:
            os.makedirs(parent, exist_ok=True)
            # The grader reads /output as another user: keep the folder
            # traversable and the file world-readable (chmod below). A
            # failed folder chmod must not stop the write itself.
            try:
                os.chmod(parent, 0o755)
            except OSError:
                pass
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(story)
        try:
            os.chmod(OUTPUT_PATH, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {OUTPUT_PATH}: {exc}", file=sys.stderr)
    print(story)
    return 0


if __name__ == "__main__":
    sys.exit(main())
