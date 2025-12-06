from pathlib import Path

import mdformat

input_file = Path("tests/input.md")
output_file = Path("tests/output.md")


def main():
    unformatted = input_file.read_text(encoding="utf-8")
    formatted = mdformat.text(
        unformatted,
        extensions=[
            "mkdocs",
            "mkdocs_quickfixes",
        ],
    )
    output_file.write_text(formatted, encoding="utf-8")
    print("Done")


if __name__ == "__main__":
    main()
