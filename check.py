"""Grade a model's solution against Jason's accepted answers, without revealing them.

    uv run check.py claude-code-opus-5.5 1

Runs llms/<name>/day_NN.py with the input path as its only argument, takes the last
two non-empty lines it prints as part 1 and part 2, and says right or wrong for each.
Every run is appended to llms/results.md.
"""

import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

from fetch import answers, fetch_input

HERE = Path(__file__).parent
LLMS = HERE / "llms"
TIMEOUT = 300  # seconds


def run(program: Path, input_path: Path) -> tuple[list[str], float]:
    start = time.perf_counter()
    try:
        done = subprocess.run(
            [sys.executable, str(program), str(input_path)],
            capture_output=True, text=True, timeout=TIMEOUT, cwd=HERE,
        )
    except subprocess.TimeoutExpired:
        sys.exit(f"timed out after {TIMEOUT}s")
    seconds = time.perf_counter() - start
    if done.returncode != 0:
        sys.exit(f"crashed:\n{done.stderr}")
    lines = [line.strip() for line in done.stdout.splitlines() if line.strip()]
    return lines[-2:], seconds


if __name__ == "__main__":
    if len(sys.argv) != 3 or not sys.argv[2].isdigit():
        sys.exit(__doc__)
    name, day = sys.argv[1], int(sys.argv[2])

    expected = answers(day)
    if len(expected) < 2:
        sys.exit(f"day {day}: gate closed, nothing to check against")

    program = LLMS / name / f"day_{day:02d}.py"
    if not program.exists():
        sys.exit(f"no {program.relative_to(HERE)}")

    got, seconds = run(program, fetch_input(day))
    marks = ["✓" if i < len(got) and got[i] == want else "✗" for i, want in enumerate(expected)]
    print(f"{name} day {day}: part 1 {marks[0]}  part 2 {marks[1]}  ({seconds:.2f}s)")

    with (LLMS / "results.md").open("a") as log:
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        log.write(f"| {stamp} | {name} | {day} | {marks[0]} | {marks[1]} | {seconds:.2f} |\n")
