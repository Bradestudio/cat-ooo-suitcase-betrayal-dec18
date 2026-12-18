"""Cat's Out-of-Office: one auto-reply line, written to /output/entry.txt.

Hook: the cat is not covering for its owner — it is holding the inbox
hostage over a suitcase betrayal and one tiny hotel shampoo.
"""

import os

LINE = (
    "Cat's auto-reply: he's on vacation without me, a betrayal I "
    "discovered from inside his suitcase. Your email waits until he "
    "explains the tiny hotel shampoo he chose over an apology."
)


def main() -> None:
    # Gate self-check: UTF-8 text of 1 to 200 characters, not only space.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
