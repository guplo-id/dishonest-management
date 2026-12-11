"""Write the dog's one-line Yelp review to the entry file."""

from pathlib import Path

ENTRY = (
    "★★★☆☆ He hides pills in cheese like I can't count, apologizes "
    "when he steps on my paw, and calls the vet a 'surprise trip'—warm lap, "
    "dishonest management."
)
LIMIT = 199


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT
    assert ENTRY.strip() == ENTRY
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"{len(ENTRY)}/{LIMIT} chars")


if __name__ == "__main__":
    main()
