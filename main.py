#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry generator."""
import os
import sys

LINE = "In 200 metres, do whatever you want. I am no longer involved in this trip."

def validate(line):
    """Check the gate rules: single line, 1-200 chars, not blank, UTF-8."""
    if "\n" in line or "\r" in line:
        sys.exit("line must be a single line")
    if not (1 <= len(line) <= 200):
        sys.exit("line length must be 1-200 characters")
    if not line.strip():
        sys.exit("line must not be only whitespace")
    line.encode("utf-8")  # raises if not encodable
    return line

def main():
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(len(line))

if __name__ == "__main__":
    main()
