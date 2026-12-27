"""Write the one-line entry to /output/entry.txt."""

from pathlib import Path

LINE = (
    "When the dots vanished, I switched the rice cooker from two cups "
    "to one: the smallest breakup I've ever catered."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
