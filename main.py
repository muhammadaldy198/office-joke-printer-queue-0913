import os

# One sentence, under 200 characters, punchline last.

JOKE = (
    "Our confidential layoff list sat in the printer queue for an hour "
    "because everyone named on it was politely letting the person ahead "
    "of them go first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
