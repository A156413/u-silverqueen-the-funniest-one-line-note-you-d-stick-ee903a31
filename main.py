"""Write one bathroom-mirror sticky note to /output/entry.txt."""

import os

NOTE = "Morning, love: you're adored, you're late, and there's toothpaste on your chin."


def main() -> None:
    assert 1 <= len(NOTE) <= 140, f"note must be 1-140 characters, got {len(NOTE)}"
    assert "\n" not in NOTE, "note must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(NOTE + "\n")
    except OSError:
        # Local runs may not be able to write /output; stdout still carries it.
        pass
    print(NOTE)


if __name__ == "__main__":
    main()
