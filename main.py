"""Text From Dad: write one dad text reply to /output/entry.txt.

The line is a dad's literal-minded landing check: he wants proof his
kid arrived, not proof that an airplane exists.
"""

import os

LINE = (
    "Text me when you land. Not the plane, you. "
    "Last time you sent a photo of a wing like that proved anything."
)


def main() -> None:
    # Gate guard: the sealed scorer only judges 1-160 UTF-8 characters.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 160"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # The grader reads outputs as another user; keep the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
