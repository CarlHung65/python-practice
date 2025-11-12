from pathlib import Path

filenames = ["cats.txt", "dog.txt"]

def read_files(filename):
    """讀取檔案內的資料"""
    try:
        contents = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        # print(f"We can't find the '{filename}' file.")
        pass
    else:
        print(contents)

for filename in filenames:
    path = Path(filename)
    read_files(path)