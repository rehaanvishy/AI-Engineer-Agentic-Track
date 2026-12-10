"""Refresh the tracked-content list in README.md."""

from pathlib import Path
import subprocess
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
START = "<!-- CONTENTS:START -->"
END = "<!-- CONTENTS:END -->"

tracked = subprocess.check_output(
    ["git", "ls-files", "-z"], cwd=ROOT
).decode().split("\0")
files = sorted(
    path for path in tracked
    if path and path != "README.md" and not path.startswith(".github/")
)

lines = [f"- [`{path}`]({quote(path, safe='/')})" for path in files]
if not lines:
    lines = ["No project files have been added yet."]

readme = README.read_text()
if readme.count(START) != 1 or readme.count(END) != 1:
    raise SystemExit("README.md must contain exactly one contents marker pair")
before, rest = readme.split(START, 1)
_, after = rest.split(END, 1)
README.write_text(before + START + "\n" + "\n".join(lines) + "\n" + END + after)
