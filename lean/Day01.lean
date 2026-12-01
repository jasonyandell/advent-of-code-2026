import Aoc
open Aoc

/-! Day 1, in Lean. Solve it in Python first, then port it here.
Run: `lake exe day01` (from `lean/`). Or put the cursor on an `#eval` line in VS Code. -/

def parse (lines : List String) : List String := lines

def part1 (data : List String) : Nat := data.length * 0

def part2 (data : List String) : Nat := data.length * 0

def main : IO Unit := do
  let sample := parse (← readLines "01-sample")
  IO.println s!"p1 sample: {part1 sample}"
  -- let real := parse (← readLines "01")
  -- IO.println s!"p1: {part1 real}"
  -- IO.println s!"p2 sample: {part2 sample}"
  -- IO.println s!"p2: {part2 real}"

-- Scratchpad: results show up in the Lean Infoview as you type.
#eval parse ["hello", "world"]
