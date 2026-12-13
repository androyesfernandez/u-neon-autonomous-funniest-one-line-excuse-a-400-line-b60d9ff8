"""Entry point: write the final 101-character excuse line, plus one trailing newline, to /output/entry.txt."""

import os

ENTRY_LINE = "The user said 'just' hello world, so I, an AI agent, panicked into a 400-line config in self-defense."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
