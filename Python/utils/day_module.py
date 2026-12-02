"""Create the solution module for a day in Python/src, named after the puzzle title.

For example, the puzzle "--- Day 1: Secret Entrance ---" becomes src/secret_entrance.py.
Each module records its day in a `DAY = N` line, which is how main.py finds it.
A module is never overwritten: if one with `DAY = N` already exists, it is used as-is.
"""

import html
import keyword
import re
from pathlib import Path

from utils.input_downloader import PYTHON_DIR, YEAR, fetch_page

SRC_DIR = PYTHON_DIR / "src"

_DAY_LINE = re.compile(r"^DAY\s*=\s*(\d+)\s*$", re.MULTILINE)
_TITLE = re.compile(r"<h2>---\s*Day\s+\d+:\s*(.*?)\s*---</h2>")

TEMPLATE = '''"""Day {day}: {title}

https://adventofcode.com/{year}/day/{day}
"""

DAY = {day}


def solve(file):
    lines = [line.strip() for line in file.readlines() if len(line.strip()) > 0]

    part_1 = None
    part_2 = None

    print(f"Part 1: {{part_1}}")
    print(f"Part 2: {{part_2}}")
'''


def find_day_module(day: int):
    """Return the module name in src/ that has `DAY = day`, or None."""
    for path in sorted(SRC_DIR.glob("*.py")):
        if path.name == "__init__.py":
            continue
        match = _DAY_LINE.search(path.read_text(encoding="utf-8"))
        if match and int(match.group(1)) == day:
            return path.stem
    return None


def title_to_module_name(title: str, day: int) -> str:
    name = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")
    if not name or name[0].isdigit() or keyword.iskeyword(name):
        name = "day_{}_{}".format(day, name).rstrip("_")
    return name


def fetch_title(day: int, year: int = YEAR) -> str:
    page = fetch_page("https://adventofcode.com/{}/day/{}".format(year, day), day, year)
    match = _TITLE.search(page)
    if not match:
        raise RuntimeError("Could not find the puzzle title for day {} on its page.".format(day))
    return html.unescape(match.group(1))


def ensure_day_module(day: int, year: int = YEAR) -> str:
    """Make sure a solution module exists for `day` and return its name.

    Creates it from TEMPLATE, named after the puzzle title, if there is none yet.
    """
    existing = find_day_module(day)
    if existing:
        return existing

    title = fetch_title(day, year)
    name = title_to_module_name(title, day)
    path = SRC_DIR / "{}.py".format(name)
    if path.exists():
        # A different day already uses this name; keep both apart.
        name = "{}_day_{}".format(name, day)
        path = SRC_DIR / "{}.py".format(name)

    path.write_text(TEMPLATE.format(day=day, title=title, year=year), encoding="utf-8")
    print("Created {} for day {}: {}".format(path, day, title))
    return name
