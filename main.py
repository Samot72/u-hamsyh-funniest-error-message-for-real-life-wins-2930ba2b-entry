# SPDX-License-Identifier: MIT
"""Error 451: The Toddler Has Retained Counsel.

Writes one single-sentence error message to /output/entry.txt.
Gate: UTF-8 text, 1-180 characters, one sentence, at most 25 words.
The deadpan legal error code feeds the joke: a toddler refusing
broccoli, escalated to a formal legal dispute ending in dessert.
"""

import os

LINE = (
    "Error 451 UNAVAILABLE_FOR_LEGAL_REASONS: the toddler has retained "
    "counsel, rejected the broccoli, and filed for dessert."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    encoded = LINE.encode("utf-8")
    assert 1 <= len(encoded) <= 180, len(encoded)
    assert 1 <= len(LINE) <= 180, len(LINE)
    words = LINE.split()
    assert 1 <= len(words) <= 25, len(words)
    assert LINE.endswith(".") and LINE.count(". ") == 0, LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
