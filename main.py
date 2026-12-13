"""Write one bathroom-mirror sticky note to /output/entry.txt.

Final revision:
- Draft 1: "you're wonderful" -- warm but generic, joke landed flat.
- Draft 2: "you're adored" -- shorter and more intimate, so the turn
  from adoration to urgency to the toothpaste reveal hits harder.
- Final: swapped the colon for an em dash and added "yes, that's"
  so it reads like a real note from someone who already knows
  you'll check the mirror twice. Still one line, well under the
  140-character contest cap (asserted below as a length gate).
"""

import os

ENTRY = "Morning, love — you're adored, you're late, and yes, that's toothpaste on your chin."


def main() -> None:
    # Length gate: one line, 1-140 characters (contest limit).
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        # Local runs may not be able to write /output; stdout still carries it.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
