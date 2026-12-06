"""The Friday Ship Lie-Off entry.

Writes a single 140-char-or-fewer line to /output/entry.txt:
the most convincing lie a developer tells themselves right
before shipping on a Friday.
"""
import os

LINE = (
    "It's Friday 4:57pm, but I tested it on staging \u2014 and staging "
    "is exactly like production except for the users, the data, and "
    "the traffic."
)


def main():
    # Gate: the entry must be 1-140 characters of non-whitespace UTF-8.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
