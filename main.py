"""Write the winning deadline excuse to entry.txt.

Standard library only. Deterministic: writes one fixed line, no
trailing newline, so the file is exactly the entry text.
"""

import os

LINE = "I was locked out of my own house by my own smart lock. It won."

# Gate from competition.yaml: entry.txt must be UTF-8 text of
# 1 to 120 characters, not only white space. Fail loudly here
# instead of silently submitting an invalid entry.
assert 1 <= len(LINE) <= 120 and LINE.strip(), "entry violates the 120-char gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
