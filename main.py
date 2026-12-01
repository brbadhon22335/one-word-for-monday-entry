"""One Word for Monday — writes the replacement name for Monday.

The word is "Firstday": Monday is the first day of the working week,
and First + day reads as a proper day-name (like Sun + day), brisk,
instantly pronounceable, and it slides into any sentence where Monday
would go: "See you on Firstday morning."
"""

import os

# The single word offered as Monday's new name. 8 characters, no spaces,
# inside the gate's 1-20 character limit.
WORD = "Firstday"


def main() -> None:
    assert 1 <= len(WORD) <= 20 and WORD.strip(), "word must pass the gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
