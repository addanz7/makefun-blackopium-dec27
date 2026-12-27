import os

ENTRY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

def main():
    with open(ENTRY_PATH, encoding="utf-8") as f:
        text = f.read()
    if not text.strip() or len(text) > 1000:
        raise ValueError("entry.txt must be non-empty and at most 1000 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
