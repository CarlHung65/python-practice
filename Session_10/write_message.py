from pathlib import Path

path = Path("programming.txt")
lines = "I love programming.\n"
lines += "I love creating new games.\n"
lines += "I also love working with data."

path.write_text(lines)