"""Explain a cloud engineer's job to a grandmother, in one sentence.

Grandmothers understand cupboards, shelves and rent. They do not
need the word "infrastructure" anywhere near their afternoon tea.
"""

import os

LINE = (
    "Grandma, I rent invisible shelves in other people's warehouses "
    "so companies can store their photos without buying a bigger cupboard."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
