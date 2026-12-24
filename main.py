"""One-line excuse from a guilty alarm clock, for the make.fun bounty.

Writes the line to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output),
falling back to the current directory if that write fails, and also
prints the line to stdout.
"""

import os

LINE = (
    "Sorry, I watched you sleep so peacefully at 6:59 that I reported "
    "my own beep to the pillow union, and they voted 3-0 to let you "
    "miss your 8 a.m. meeting."
)


def validate(line):
    """The judged line must be a single line of 1-160 characters."""
    assert 1 <= len(line) <= 160, "line must be 1-160 characters"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line.strip(), "line must not be only whitespace"
    return line


def write_entry(line):
    """Write the line to entry.txt in the output dir, with a fallback."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


def main():
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
