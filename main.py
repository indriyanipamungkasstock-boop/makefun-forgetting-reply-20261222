"""Funniest One-Line Excuse for Forgetting to Reply.

Writes a single original excuse (one sentence, under 200 characters)
to /output/entry.txt.
"""

import os

EXCUSE = (
    "Sorry \u2014 I started typing a reply, then spent three days "
    "researching whether 'haha' or 'lol' made me sound more "
    "emotionally available."
)


def main() -> None:
    # The gate requires 1-200 characters, so enforce it before writing.
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
