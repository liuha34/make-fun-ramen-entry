from pathlib import Path

entry = "Simmer miso, tahini, chili crisp and soy in hot chicken broth; add springy noodles, a jammy egg and scallions—the sesame heat clings like a warm hug."
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(entry, encoding="utf-8")
