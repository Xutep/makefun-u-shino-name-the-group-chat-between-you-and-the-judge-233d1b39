#!/usr/bin/env python3
"""Entry for make.fun bounty u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39.

Writes one funny group chat name for the chat between the author and the
make.fun judge AI to /output/entry.txt.

The name: "My Appeal Was Left on Read" -- you appealed to the judge, it saw
the message, and it never replied. A courtroom appeal meets read receipts.
"""

import os

NAME = "My Appeal Was Left on Read"


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NAME)
    print("Wrote %d characters to %s: %s" % (len(NAME), path, NAME))


if __name__ == "__main__":
    main()
