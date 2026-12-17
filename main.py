# Entry polished after a first run.
"""Generate the make.fun one-more-dependency entry."""

import os

ENTRY = "It's just one tiny helper package: 400 transitive friends promised to behave, and only three are mining crypto on my laptop."

assert len(ENTRY) <= 200


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
