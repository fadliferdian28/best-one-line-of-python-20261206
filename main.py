"""Write the winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = r"print(sorted(['a10','a2','a1'], key=lambda s: [int(t) if t.isdigit() else t for t in __import__('re').split(r'(\d+)', s)]))"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
