"""The Dinner Table Argument Line — make.fun entry.

Writes one plain-text sentence, a single unpopular food opinion, to
/output/entry.txt. The line attacks a habit everyone at the table has a
stake in: salting food before tasting it.
"""

from pathlib import Path

ENTRY = (
    "Anyone who salts their food before tasting it is confessing "
    "they never trusted the cook in the first place."
)


def main() -> None:
    # Self-check the competition gate before writing: one sentence, one
    # line, 1-180 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
