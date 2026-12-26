import os

ENTRY = (
    "Simmer 500ml chicken stock with ginger, garlic, kombu 15 min, whisk in "
    "miso-sesame tare, add fresh ramen noodles boiled 90 seconds, top with "
    "ajitama, scallions, nori, chashu torched till fat crackles."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
