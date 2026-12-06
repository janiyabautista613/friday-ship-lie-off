"""Friday Ship Lie-Off entry.

Writes one line (<=140 chars): the most convincing lie a developer tells
themselves right before shipping on a Friday.
"""

import os

LINE = "The tests are green, it's Friday, and if it breaks, it breaks after I've logged off — Monday-me can handle it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
