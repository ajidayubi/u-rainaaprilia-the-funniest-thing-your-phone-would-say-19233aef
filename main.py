"""The Funniest Thing Your Phone Would Say entry.

The joke needs the phone's own voice and one true detail after
another: the screen time it reports, the 3 a.m. searches it keeps,
and the text typed, deleted and retyped nine times it watched being
written. The punchline turns the usual complaint around: somehow the
phone is the one with a battery problem. Written to /output/entry.txt.
"""
import os

ENTRY = (
    "I've seen your screen time, your 3 a.m. searches, and the text "
    "you typed, deleted, and retyped nine times — and somehow I'm "
    "the one with a battery problem."
)


def main():
    # Sandbox runs write to /output; local runs fall back to ./output.
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
