from pathlib import Path

entry = "Whisk 1 tbsp miso, 1 tsp tahini, chili crisp and soy into 500ml hot chicken broth; cook ramen 3 minutes, top with a jammy egg and scallions, then float toasted sesame oil for a nutty finish."
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(entry, encoding="utf-8")
