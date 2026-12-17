"""One-line make.fun entry about a tiny dependency and its transitive plus-ones."""

ENTRY = "I only need one tiny helper package—it's bringing 400 transitive plus-ones who promised to behave in node_modules."

assert len(ENTRY) <= 200

import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
"""One-line make.fun entry about a tiny dependency and its transitive plus-ones."""
