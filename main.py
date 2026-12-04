"""Write the Planet Earth v2.0 patch note to /output/entry.txt."""

import os

NOTE = "v2.0: Fixed the recurring bug where Mondays spawned seven times per week; reduced to zero. Known issue: weekends still end without warning."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()