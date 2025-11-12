from pathlib import Path

path = Path("learning_python.txt")

contents = path.read_text()

new_contents = contents.replace("python", "C#")

print(new_contents)