from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
RATING = "★★☆☆☆"
REVIEW = (
    "Third packet this week, boiled at 2:07 a.m. in the mug you still haven't "
    "washed. I was emergency food, not a lifestyle. Would not be eaten here again."
)
ENTRY_TEXT = " ".join((RATING, REVIEW))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
