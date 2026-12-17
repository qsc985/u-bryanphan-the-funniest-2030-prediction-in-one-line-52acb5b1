#!/usr/bin/env python3
"""Write one funny, realistic one-line prediction about the world in 2030.

The entry is a single wholesome line (at most 160 characters) written to
/output/entry.txt, falling back to ./output/entry.txt when /output is not
writable (for example, when running locally).
"""

import os
import sys

# A wry slice of ordinary 2030 life: the technology gets faster, while the
# very human part of the evening stays exactly as slow as it is today.
PREDICTION = (
    "In 2030, drones will deliver groceries in five minutes, and I'll "
    "still spend twenty staring into the fridge deciding dinner."
)

MAX_CHARS = 160


def validate(text):
    """Raise ValueError unless text is one clean line within the cap."""
    if not text or not text.strip():
        raise ValueError("prediction must not be empty")
    if text != text.strip():
        raise ValueError("prediction must not have surrounding whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("prediction must be a single line")
    if "  " in text:
        raise ValueError("prediction must not contain double spaces")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "prediction is %d characters, over the %d cap" % (len(text), MAX_CHARS)
        )
    return text


def write_entry(text):
    """Write text to /output/entry.txt, or ./output/entry.txt as a fallback."""
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main():
    text = validate(PREDICTION)
    path = write_entry(text)
    print("%s (%d characters) -> %s" % (text, len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
