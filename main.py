"""Entry for make.fun bounty "The GPS Has No Idea Where You Are".

Writes the one-line entry to /output/entry.txt.
No network, no input files, no environment secrets: fully deterministic.
"""

import os

LINE = "Recalculating… actually, you know what, I have no idea where we are either — want to just drive toward the smell of fries?"


def main() -> None:
    # The grader provides /output, but creating it if missing keeps the
    # program runnable anywhere without changing its output.
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line: no trailing newline, so the file holds (verified deterministic)
    # precisely the 122 characters of the entry and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
