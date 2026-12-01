"""Talk to adventofcode.com as Jason, politely. Never submits anything.

    uv run fetch.py 2          download day 2's input to data/02.txt (once; cached)
    uv run fetch.py 2 --gate   is day 2 fully solved? exit 0 = gate open, exit 1 = closed

The gate is the bot rule: a model may only work a day once this account has both stars.
It never prints the answers; `check.py` compares against them.
The session cookie lives in the macOS Keychain:
    security add-generic-password -s adventofcode -a jason -w
"""

import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

YEAR = 2026
DATA = Path(__file__).parent / "data"
USER_AGENT = "advent-of-code-2026 personal fetch.py (urllib; cached, low volume)"


def session() -> str:
    try:
        out = subprocess.run(
            ["security", "find-generic-password", "-s", "adventofcode", "-a", "jason", "-w"],
            capture_output=True, text=True, check=True,
        )
    except subprocess.CalledProcessError:
        sys.exit("no AoC cookie in Keychain; run:\n  security add-generic-password -s adventofcode -a jason -w")
    return out.stdout.strip()


def get(path: str) -> str:
    req = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}{path}",
        headers={"Cookie": f"session={session()}", "User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(req) as resp:
        return resp.read().decode()


def fetch_input(day: int) -> Path:
    target = DATA / f"{day:02d}.txt"
    if target.exists() and target.stat().st_size > 0:
        print(f"{target.name} already here, not downloading again")
        return target
    target.write_text(get(f"/day/{day}/input"))
    print(f"saved {target.name}")
    return target


def answers(day: int) -> list[str]:
    """Jason's accepted answers, cached once both stars are in."""
    cache = DATA / f"{day:02d}-answers.txt"
    if cache.exists():
        return cache.read_text().splitlines()
    try:
        page = get(f"/day/{day}")
    except urllib.error.HTTPError as err:
        if err.code == 404:  # not unlocked yet
            return []
        raise
    found = re.findall(r"Your puzzle answer was <code>(.*?)</code>", page)
    if len(found) == 2:
        cache.write_text("\n".join(found) + "\n")
    return found


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or not args[0].isdigit():
        sys.exit(__doc__)
    day = int(args[0])
    if "--gate" in args:
        found = answers(day)
        if len(found) < 2:
            sys.exit(f"day {day}: {len(found)} of 2 stars. Gate closed, no bot.")
        print(f"day {day}: both stars. Gate open.")
    else:
        fetch_input(day)
