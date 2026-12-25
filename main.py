import os

TEXT = (
    "3:07 PM, still empty. Since noon I've watched 14 unread emails, "
    "1 cold spoon, and your 'back in 5' note. Refill me before I reply-all."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
