"""One line: the funniest excuse for running late today.

Writes the line to /output/entry.txt (the judged artifact, 1-200 chars)
and prints it.
"""

import os

LINE = (
    "Sorry I'm late \u2014 the office printer finally printed the resignation "
    "letter I queued in 2019, and convincing my boss it was history, not "
    "news, took twenty minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
