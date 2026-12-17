#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry to entry.txt.

The entry pairs one reusable fill-in formula with one filled example.
It stays under 40 words in total and under the 280-character gate:
a named recipient, a recent trigger that proves the email is not a
blast, a similar peer, a measurable result, and a timeframe. The
"how" leaves the method for the email body, which is the reason to
open; there is no fake "Re:", no hype, and nothing spam-like.
"""

import os
import stat

ENTRY = (
    "Formula: [Name], after [recent trigger]: how [similar peer] "
    "[measurable result] in [timeframe]?\n"
    "Example: Maya, after Acme's Berlin launch: how Loomly cut "
    "onboarding drop-offs 31% in 6 weeks?\n"
)


def output_path() -> str:
    """Return where the grader expects entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def check(entry: str) -> None:
    """Fail loudly rather than ship an entry the gate would reject."""
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-280")
    if len(entry.split()) >= 40:
        raise ValueError(f"entry is {len(entry.split())} words, limit is under 40")


def main() -> None:
    check(ENTRY)
    # Outputs must stay readable by the grader's user.
    os.umask(0o022)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
