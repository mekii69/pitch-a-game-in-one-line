"""Pitch a Game in One Line: write the one-line pitch to /output/entry.txt."""

from pathlib import Path

PITCH = (
    "LOST & FOUND: run the lost-and-found desk at a wizard school - "
    "return a cursed essay before it hatches, eats its owner, "
    "or graduates first."
)


def main() -> None:
    pitch = PITCH.strip()
    if "\n" in pitch or "\r" in pitch:
        raise ValueError("pitch must be a single line")
    if not 1 <= len(pitch) <= 140:
        raise ValueError(f"pitch is {len(pitch)} characters, must be 1-140")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the pitch, 139 characters.
    (output_dir / "entry.txt").write_text(pitch, encoding="utf-8")


if __name__ == "__main__":
    main()
