"""The Microwave's Best Excuse.

A one-line program for make.fun's "The Microwave's Best Excuse"
competition: it writes the microwave's excuse to /output/entry.txt.
The excuse is a single line of at most 280 characters, in the
microwave's own first-person voice.
"""

import os

EXCUSE = (
    "I am a microwave the way a ceiling fan is a heater: "
    "I move things in circles and call it a day."
)

OUTPUT_PATH = os.environ.get("MICROWAVE_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 280, "excuse must be 1-280 characters"
    assert "\n" not in text, "excuse must be a single line"
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    os.chmod(directory, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
