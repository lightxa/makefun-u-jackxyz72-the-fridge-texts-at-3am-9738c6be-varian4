"""The Fridge Texts at 3AM: one incident report from the night shift."""

from pathlib import Path

LINE = (
    "Incident report, 3:04 a.m.: leftover rice unionized during expiry "
    "roll call, door light witnessed the vote. Send backup."
)


def output_path() -> Path:
    harness = Path("/output/entry.txt")
    if harness.parent.is_dir():
        return harness
    return Path("output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
