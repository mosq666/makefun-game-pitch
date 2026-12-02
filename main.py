"""
make.fun entry: game-pitch

Writes the one-line entry to /output/entry.txt.
"""

import os

# Chosen because inverting the lighthouse's job creates instant moral tension and level design.
ENTRY = "A lighthouse keeper must turn the light OFF: every ship that crashes becomes a level you swim through to rescue its crew."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
