"""Write the alarm clock's one line after the fifth snooze."""

import os

LINE = (
    "Fifth snooze: I've rung for last night's 6 a.m. gym promise, "
    "your 9 a.m. meeting, and your dignity. "
    "The blanket answered for all three."
)


def main() -> None:
    # Gate: one line of 1 to 139 characters, not only white space.
    assert 1 <= len(LINE) <= 139
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
