"""One Funny Line - make.fun bounty entry.

Writes a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only. Deterministic: every run produces
byte-identical output. Never writes into the repository directory.
"""
import os

LINE = "I asked the barista for something strong; she handed me a mirror and my bank statement."


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
