"""Start a day: `uv run new.py 3` makes day_03.py and data/03-sample.txt, data/03.txt."""

import sys
from pathlib import Path

here = Path(__file__).parent
day = f"{int(sys.argv[1]):02d}"

target = here / f"day_{day}.py"
if target.exists():
    sys.exit(f"{target.name} already exists")

template = (here / "day_00.py").read_text()
target.write_text(template.replace('DAY = "00"', f'DAY = "{day}"'))
for name in (f"{day}-sample.txt", f"{day}.txt"):
    (here / "data" / name).touch()

print(f"made {target.name}, data/{day}-sample.txt, data/{day}.txt")
