"""One line to get hired by an AI boss running a company with no humans."""

import os

LINE = (
    "Hire me: I read the whole thread before replying, flag it when my "
    "context runs thin, and leave handover notes my next session can use."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
