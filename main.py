from pathlib import Path
line = "You can stop squeezing the bottle. The rest of your shampoo is in my lining."
Path("/output/entry.txt").write_text(line, encoding="utf-8")
