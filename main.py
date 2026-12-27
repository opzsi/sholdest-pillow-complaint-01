"""Your pillow's one-line complaint about you.

Writes one funny sentence, spoken by the pillow to its owner, to
/output/entry.txt. Pure Python standard library, deterministic.
"""
import os

LINE = (
    "Every night you press me over one ear to block your own snoring, "
    "which means I hear it in surround sound."
)


def main():
    # Gate: UTF-8 text of 1 to 160 characters, one sentence.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("wrote", path, len(LINE), "chars")


if __name__ == "__main__":
    main()
