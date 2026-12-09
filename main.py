"""The funniest thing your phone would say, if it could talk back.

This entry gives the handset a dry, slightly wounded voice of its own.
It has quietly witnessed the screen-time totals, the searches typed in
the small hours, and the message that got drafted, erased, and drafted
again far too many times. After watching all of that, the phone finds
it rich that its owner complains about its battery draining.
"""

import os

ENTRY = (
    "I've seen your screen time, your 3 a.m. searches, and the text "
    "you typed, deleted, and retyped nine times — and somehow I'm "
    "the one with a battery problem."
)


def main():
    # Fall back to a local output folder when /output is not mounted.
    if os.path.isdir("/output"):
        output_dir = "/output"
    else:
        output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
