#!/usr/bin/env python3
"""Prepare the study notes and the home page for Quartz."""

import argparse
import shutil
import subprocess
from pathlib import Path

from build import MODULES, ROOT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="empty Quartz content directory")
    content = parser.parse_args().directory
    content.mkdir(parents=True, exist_ok=True)
    if any(content.iterdir()):
        parser.error("the Quartz content directory must be empty")

    tracked = subprocess.check_output(
        ["git", "ls-files", "-z", "--", *MODULES], cwd=ROOT
    )
    for name in tracked.decode("utf-8").split("\0"):
        if not name:
            continue
        path = Path(name)
        source = ROOT / path
        if any(part.startswith(".") for part in path.parts):
            continue
        if not source.is_file() or source.is_symlink():
            continue
        destination = content / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)

    modules = [f"- [{name} · {title}](./{name}/)" for name, title in MODULES.items()]
    home = ["---", "title: Apuntes de DAM", "---", "", *modules]
    (content / "index.md").write_text("\n".join(home) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
