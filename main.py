"""Entry for the make.fun bounty "The GPS Has No Idea Where You Are".

This program writes one lost-GPS line to /output/entry.txt.
It uses only the Python standard library and does nothing else.
"""

import os

# The exact entry line for this bounty.
LINE = "Recalculating… actually, you know what, I have no idea where we are either — want to just drive toward the smell of fries?"

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Make sure the output folder exists before writing.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the line exactly as given, with no trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
