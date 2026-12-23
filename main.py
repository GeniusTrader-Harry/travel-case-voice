from pathlib import Path
line = "On the way out, your shampoo had its own bag. On the way back, I was it."
Path("/output/entry.txt").write_text(line, encoding="utf-8")
