"""Write the series so far for show no. 1032 to /output/entry.txt."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from series_text import entry_text


def write_entry(out_dir: str, text: str) -> str:
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    return path


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = entry_text()
    path = write_entry(out_dir, text)
    print("wrote %d chars to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
