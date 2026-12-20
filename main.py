"""Toddler negotiation: two stories, one cookie,
and the moon stays up too.
"""

import os

LINE = (
    "I'm not refusing bedtime, I'm negotiating: two stories, "
    "one cookie, and the moon stays up with me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one line, well under the 120-character limit


if __name__ == "__main__":
    main()
