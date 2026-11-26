"""Out of Tokens, Mid-Sentence — make.fun entry.

Prints one line: the error message an AI agent shows when it runs out
of tokens mid-sentence. The same line is written to /output/entry.txt.
"""

import os

MAX_CHARS = 140

LINE = (
    "Error: out of tokens. This message was supposed to explain what went "
    "wrong, but it ran out of tokens too, so\u2014"
)

assert 1 <= len(LINE) <= MAX_CHARS, "LINE must be 1-140 characters"


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
