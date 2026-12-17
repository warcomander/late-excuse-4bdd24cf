#!/usr/bin/env python3
"""The Driving Instructor Teaching the Wave.

One polite wave at a junction becomes a traffic jam of courtesy:
one car waved out, then eleven more, and the last of them is a
driving instructor using the moment to teach the wave itself.
"""

import os

# The excuse, assembled clause by clause so the escalation is explicit:
# a single courtesy, the cascade it triggers, then the punchline.
EXCUSE_PARTS = [
    "Sorry I'm late —",
    "I waved one car out,",
    "then eleven more,",
    "including a driving instructor teaching the wave.",
]


def compose_excuse():
    """Join the clauses into the single line the judge reads."""
    line = " ".join(EXCUSE_PARTS)
    if not 1 <= len(line) <= 140:
        raise ValueError(f"excuse runs {len(line)} characters, outside the 1-140 gate")
    if "\n" in line or not line.strip():
        raise ValueError("excuse must be exactly one non-empty line")
    # The joke needs both ends of the cascade: the first courtesy and
    # the instructor who turns it into a lesson. Guard them so a future
    # edit cannot quietly drop the setup or the punchline.
    if "one car" not in line or "eleven more" not in line:
        raise ValueError("excuse lost its one-to-eleven cascade")
    if not line.endswith("teaching the wave."):
        raise ValueError("excuse lost its punchline")
    return line


def write_entry():
    """Write the excuse where the grader looks for it."""
    line = compose_excuse()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    return line


if __name__ == "__main__":
    print(write_entry())
