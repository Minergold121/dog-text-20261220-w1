"""Print the funniest text a dog would send its owner."""

import os

ENTRY = (
    "hey. the couch cushion exploded by itself. i heroically ate the evidence, "
    "made your left shoe a two-piece set, and deserve dinner. "
    "p.s. squirrel saw nothing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
