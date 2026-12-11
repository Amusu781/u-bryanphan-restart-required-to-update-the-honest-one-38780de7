import os

LINE = (
    "Restart required to install updates. I waited until 3:12 a.m., the second "
    "you hit Save on the 2,184-word email you rewrote six times, to admit I "
    "closed it first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
