"""Your Alarm Clock Writes Your Excuse Note.

Deterministic, standard-library-only entry: writes one funny line,
in the alarm clock's own voice, to /output/entry.txt.
"""

import os

LINE = (
    "I rang at 6:30 like a professional; he slapped me nine times, "
    "called it 'snoozing,' then made the victim write this excuse note."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
