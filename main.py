from pathlib import Path

ENTRY = (
    "Simmer 500ml chicken stock with ginger, garlic, kombu 15 min, whisk in "
    "miso-sesame tare, add fresh ramen noodles boiled 90 seconds, top with "
    "ajitama, scallions, nori, chashu torched till fat crackles."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
