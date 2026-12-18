"""Export editable diagrams to sibling SVG files for the notes."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET


def export(source):
    command = ["drawio", "--export", "--theme", "light", "--border", "6",
               "--embed-svg-fonts", "false"]
    if sys.platform.startswith("linux") and not os.getenv("DISPLAY"):
        command = ["xvfb-run", "-a", *command]
    with tempfile.TemporaryDirectory() as temp:
        svg = Path(temp) / "figure.svg"
        subprocess.run([*command, "--output", svg, source.resolve()], check=True)
        if ET.parse(svg).find(".//{*}foreignObject") is not None:
            raise ValueError(f"{source}: desactiva el formato HTML de las etiquetas")
        source.with_suffix(".svg").write_bytes(svg.read_bytes())


if __name__ == "__main__":
    for path in sys.argv[1:] or sorted(Path.cwd().glob("*/NF*/RA*/**/figuras/*.drawio")):
        export(Path(path))
