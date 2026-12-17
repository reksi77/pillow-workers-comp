import os

LINE = (
    "You used me as a neck brace for 9 hours straight, so I filed "
    "for workers' comp — that's your 15 minutes late."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
