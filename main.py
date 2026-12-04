"""One-emoji wallet mood — a make.fun entry.

Writes the single emoji that sums up the wallet today to entry.txt.
"""
import os

TEXT = '🫠'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
