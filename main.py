"""Entry for the make.fun bounty One Egg, One Seriously Upgraded Breakfast.

Mechanism: one egg fried on a Parmesan skirt as the single addition,
with exact measure, pan, heat and minutes, a salty-crisp to runny-yolk
contrast glossing every bite, and Maya stealing the edge at the close.
Output is 174 characters, inside the 180-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "Fry 1 egg on 2 tbsp grated Parmesan, nonstick pan, medium heat, "
    "2 min: lacy golden salty-crisp skirt, tender white, rich runny "
    "yolk glossing every bite. Maya steals the edge."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
