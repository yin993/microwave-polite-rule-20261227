import os

LINE = (
    "Dearest colleagues, if your lunch once swam, please cover it, "
    "wipe the splashes, and accept our fragrant thanks in advance."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
