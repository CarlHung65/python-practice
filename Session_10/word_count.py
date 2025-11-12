from pathlib import Path

def count_words(filename):
    """計算檔案內有多少字"""
    try:
        contents = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"Sorry, the file {filename} does not exist.")
    else:
        words = contents.split()
        num_words = len(words)
        print(f"The {filename} have {num_words} words.")

filenames = ["alice.txt", "little_women.txt", "moby_dick.txt", "Siddhartha.txt"]
 
for filename in filenames:
    path = Path(filename)
    count_words(path)
