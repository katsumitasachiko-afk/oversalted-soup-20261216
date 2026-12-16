#!/usr/bin/env python3
"""Write the deterministic rescue-plan entry for the soup competition."""

import os
from pathlib import Path


ENTRY = """1. For a 6-litre full pot, use the largest heat-safe container. Add 2 litres unsalted stock (or water) and 250 g unseasoned noodles: approximately 8 litres leaves 6/8 = 75% of the salt, 25% lower.
2. Boil, then simmer 10 minutes, stirring once, until thoroughly tender. Noodles absorb broth and add body without extra salt; keep all vegetables.
3. At minute 12, taste. If still salty, add 500 ml more unsalted stock; simmer 3 minutes and taste again. The extra dilution reduces saltiness about 31% from the original.
4. By minute 20, stir in 1 tablespoon lemon juice and 1 tablespoon olive oil; serve hot.
Why it works: dilution lowers the salt concentration, while noodles and vegetables add unsalted bulk."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    with output_path.open("w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(ENTRY)
        output_file.write("\n")


if __name__ == "__main__":
    main()
