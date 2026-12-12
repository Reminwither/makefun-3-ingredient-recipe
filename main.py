"""Write the make.fun competition entry to a file.

Contract:
    Running this script writes ENTRY_TEXT, exactly, with no trailing
    newline, to ``entry.txt`` inside the directory named by the
    ``MAKEFUN_OUTPUT_DIR`` environment variable (default: ``/output``).
    The output directory is created if it does not already exist.

The entry is a single line of 153 characters (within the 160 limit).
It uses three ingredients -- feta, cherry tomatoes and pita -- and
elevates them with two tricks: ice water whips the feta cloud-soft,
and a dry hot pan blisters the tomatoes in four minutes. Warm pita
drags through the pooled juices.
"""

import os

ENTRY_TEXT = (
    "Whip 200g feta with 3 tbsp ice water till cloud-soft, spoon over "
    "cherry tomatoes blistered 4 minutes in a dry hot pan, drag warm "
    "pita through the juices."
)

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def write_entry(text: str, output_dir: str) -> str:
    """Write ``text`` verbatim to ``entry.txt`` in ``output_dir``.

    Creates ``output_dir`` if needed and returns the path written.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def main() -> None:
    """Resolve the output directory from the environment and write the entry."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    write_entry(ENTRY_TEXT, output_dir)


if __name__ == "__main__":
    main()
