"""Write the one-line competition entry to its resolved destination."""

import os
import sys
from pathlib import Path

# The exact entry text, written with no trailing newline.
ENTRY_TEXT = "At 1%, my life is flashing before my screen, mostly in update prompts."


def resolve_destination():
    """Resolve output: env dir, env path, last argument, then /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        path = Path(output_path)
        if path.is_dir():
            return path / "entry.txt"
        return path

    args = sys.argv[1:]
    if args:
        path = Path(args[-1])
        if path.is_dir():
            return path / "entry.txt"
        return path

    return Path("/output/entry.txt")


def main():
    destination = resolve_destination()
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Writing raw UTF-8 bytes keeps repeated runs byte-identical.
    destination.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
