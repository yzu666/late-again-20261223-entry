"""Write the one-line excuse for being late."""

import os

# Three alarms, one union, zero punctuality: the excuse in one line.
ENTRY = " ".join(
    [
        "Sorry I'm late — I set three alarms, and all three formed",
        "a union and negotiated a later start.",
    ]
)


def main() -> None:
    """Write the one-line entry where the grader expects it."""
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")

    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
