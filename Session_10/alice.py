from pathlib import Path

path = Path("alice.txt")

try:
    contents = path.read_text(encoding="utf-8")
except FileNotFoundError:
    print(f"Sorry, the file {path} does not exist.")

words = contents.split()

num_words = len(words)

print(f"此書有{num_words}個字")