#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

make.fun bounty entry: "The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You"
(https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

Running this writes the excuse to /output/entry.txt and prints it:
exactly one line, 160 characters or fewer.
"""

import os

ENTRY = (
    "I rang at 7am, you snoozed me nine times, and by the tenth I just "
    "assumed you were conducting a sleep study and stopped ruining the data."
)

if __name__ == "__main__":
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit("entry must be 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
