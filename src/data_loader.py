# open a file ->read everything-> return as 1 string
def load_text(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:  # utf-8 tells python how to read properly
        return f.read()
