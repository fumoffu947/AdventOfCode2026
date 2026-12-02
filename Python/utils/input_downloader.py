"""Download Advent of Code puzzle inputs into Python/data/day_N.txt.

The input for a day is only downloaded when its file does not exist yet,
so the Advent of Code servers are asked for each input at most once.

Your puzzle input is tied to your account, so downloading it needs the
"session" cookie from adventofcode.com. Provide it in one of these ways:
  - the environment variable AOC_SESSION
  - the file Python/.aoc_session (ignored by git), containing only the cookie value

How to find the cookie: log in to adventofcode.com, open the browser's
developer tools, and copy the value of the "session" cookie under
Storage/Application > Cookies.
"""

import os
import urllib.error
import urllib.request
from pathlib import Path

YEAR = 2026

PYTHON_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PYTHON_DIR / "data"
SESSION_FILE = PYTHON_DIR / ".aoc_session"

# Advent of Code asks automated tools to identify themselves with contact
# info in the User-Agent header. Set AOC_USER_AGENT to override this.
DEFAULT_USER_AGENT = "github.com/fumoffu947/AdventOfCode2026 input downloader (Python urllib)"


def input_path(day: int) -> Path:
    return DATA_DIR / "day_{}.txt".format(day)


def _read_session() -> str:
    session = os.environ.get("AOC_SESSION", "").strip()
    if not session and SESSION_FILE.is_file():
        session = SESSION_FILE.read_text(encoding="utf-8").strip()
    if not session:
        raise RuntimeError(
            "No Advent of Code session cookie found. Set the AOC_SESSION "
            "environment variable or put the cookie value in {}.".format(SESSION_FILE)
        )
    return session


def download_input(day: int, year: int = YEAR, force: bool = False) -> Path:
    """Make sure the input for `day` exists locally and return its path.

    Downloads it from adventofcode.com if the file is missing (or if `force` is True).
    """
    if not 1 <= day <= 25:
        raise ValueError("Day must be between 1 and 25, got {}".format(day))

    path = input_path(day)
    if path.exists() and not force:
        return path

    data = fetch_page("https://adventofcode.com/{}/day/{}/input".format(year, day), day, year)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    # newline="" keeps the input byte-for-byte as served (no CRLF conversion on Windows).
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write(data)
    print("Downloaded input for day {} to {}".format(day, path))
    return path


def fetch_page(url: str, day: int, year: int = YEAR) -> str:
    """Fetch a page from adventofcode.com with your session cookie and return its text."""
    request = urllib.request.Request(
        url,
        headers={
            "Cookie": "session={}".format(_read_session()),
            "User-Agent": os.environ.get("AOC_USER_AGENT", DEFAULT_USER_AGENT),
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        if error.code == 404:
            raise RuntimeError(
                "Day {} of {} is not unlocked yet.".format(day, year)
            ) from error
        if error.code in (400, 500):
            raise RuntimeError(
                "Advent of Code rejected the session cookie (HTTP {}). "
                "It has probably expired; copy a fresh one.".format(error.code)
            ) from error
        raise


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python -m utils.input_downloader <day> [<day> ...]")
        sys.exit(1)
    for arg in sys.argv[1:]:
        download_input(int(arg))
