import os

LINE = (
    "Production got every commit except the magic config I have kept "
    "untracked in .gitignore since March, which our CEO discovered "
    "live at 9:04 this morning."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
