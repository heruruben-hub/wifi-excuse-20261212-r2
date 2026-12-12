#!/usr/bin/env python3
"""Write one excuse, spoken by the Wi-Fi itself, for dropping out."""

import os
import sys

LINE = (
    "I didn't drop you in the ranked final; juggling 47 devices, my red "
    "light blinked 'I need help' for an hour and you mistook my cry for buffering."
)


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 200:
        raise ValueError("entry must be at most 200 characters")
    text.encode("utf-8")
    return text


def main(argv):
    text = validate(LINE)
    targets = []
    if len(argv) > 1:
        targets.append(argv[1])
    targets.extend(["/output/entry.txt", "/tmp/entry.txt"])
    last_error = None
    for target in targets:
        try:
            directory = os.path.dirname(os.path.abspath(target))
            os.makedirs(directory, exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text + "\n")
            print(text)
            return 0
        except OSError as error:
            last_error = error
    raise SystemExit(f"could not write entry: {last_error}")


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
