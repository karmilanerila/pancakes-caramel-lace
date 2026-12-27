#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-line pancake recipe entry (caramel-lace crust): write it to /output/entry.txt."""
import os

ENTRY = "Mix 2 cups flour, 2 tsp baking powder, ½ tsp soda, 1½ cups buttermilk, 2 eggs, 3 tbsp butter; rest 10 min, medium-hot pan, dust top with coarse sugar, flip when bubbles pop: caramel-lace crust."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)  # one line, brief cap
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
