import os

LINE = (
    "Five stars: its nine-minute snooze lets me fall asleep, dream I got up "
    "and showered, then wake at 6:39 late for the second time."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
