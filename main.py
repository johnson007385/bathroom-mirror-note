"""Write the one-line bathroom mirror note to /output/entry.txt."""

import os

# Revision 1: "took the long shower" -> "stole all the hot water" — a concrete
# consequence the reader is about to feel, and parallel guilty verbs.
# Revision 2: "still somehow remain" -> "somehow I'm still" — spoken partner
# voice instead of written phrasing; added the 1-140 character gate as a guard.
NOTE = (
    "Morning, gorgeous — I used your razor, stole all the hot water, "
    "and somehow I'm still your best decision."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 140, len(NOTE)
    assert "\n" not in NOTE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
