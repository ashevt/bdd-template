"""Show a small routing map or Markdown heading line numbers without reading every page."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BRANCHES = ["docs", "specs", "control_center", ".agents/skills", "examples", "records"]


def outline(path):
    fence = None
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        marker = re.match(r"^ {0,3}(\x60{3,}|~{3,})", line)
        if marker:
            if fence is None:
                fence = marker[1]
            elif line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = None
        elif fence is None and re.match(r"^#{1,6} ", line):
            print(f"{i:4}  {line}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "page", nargs="?", type=Path, help="project Markdown file to outline"
    )
    args = parser.parse_args()
    if args.page:
        path = args.page.resolve()
        if not path.is_relative_to(ROOT) or not path.is_file() or path.suffix != ".md":
            parser.error("Choose an existing Markdown file in this project.")
        outline(path)
        return
    print("AGENTS.md")
    for branch in BRANCHES:
        folder = ROOT / branch
        if not folder.is_dir():
            continue
        entries = sorted(
            p.name + ("/" if p.is_dir() else "")
            for p in folder.iterdir()
            if not p.name.startswith(("_", "."))
        )
        print(f"  {branch}/   {'  '.join(entries)}")


if __name__ == "__main__":
    main()
