"""One-line excuse: the machine as a rescue cat only its owner can coax."""

import os

LINE = (
    "My machine is a rescue cat in a laptop costume: it runs only after "
    "three taps, one whispered 'good girl' to the fan, and zero strangers "
    "at the keyboard, so 'works on my machine' was less documentation "
    "than a warning label."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
