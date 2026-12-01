/-!
# Worked example: your 2025 Day 1 (the safe dial), ported from Python

Your Python is in the comments so you can read the two side by side.
Nothing here is about 2026. It shows the Lean moves you'll need: a structure,
parsing with `Option`, a `for` loop with `let mut`, tests with `#guard`,
and as a bonus, a proof.
-/

namespace Dial2025

/-- `(instruction, value)` in Python became a little record with named fields. -/
structure Turn where
  dir : Char
  steps : Int
  deriving Repr

/-- Python: `instruction = line[0]; value = int(line[1:])`.
`Option` is Lean's "this might fail". The `←` unwraps it or bails out with `none`. -/
def parseTurn (line : String) : Option Turn := do
  let dir ← line.toList.head?
  let steps ← (line.drop 1).toString.toInt?
  return { dir, steps }

/-- `filterMap` keeps the lines that parsed (like a comprehension with an `if`). -/
def parse (lines : List String) : List Turn :=
  lines.filterMap parseTurn

/-- One turn of the dial. Lean's `%` on `Int` never goes negative,
so the `+ 1000000000` from the Python isn't needed. (Python's `%` already works that way too!) -/
def turn (pos : Int) (t : Turn) : Int :=
  (if t.dir == 'L' then pos - t.steps else pos + t.steps) % 100

/-- Python: a `for` loop over mutable `pos` and `zeroes`.
`Id.run do` gives you the same imperative style inside a pure function. -/
def part1 (turns : List Turn) : Nat := Id.run do
  let mut pos : Int := 50
  let mut zeroes := 0
  for t in turns do
    pos := turn pos t
    if pos == 0 then zeroes := zeroes + 1
  return zeroes

/-- Python: `for i in range(value)` click by click. `[0:n]` is Lean's `range(n)`. -/
def part2 (turns : List Turn) : Nat := Id.run do
  let mut pos : Int := 50
  let mut zeroes := 0
  for t in turns do
    for _ in [0:t.steps.toNat] do
      pos := (if t.dir == 'L' then pos - 1 else pos + 1) % 100
      if pos == 0 then zeroes := zeroes + 1
  return zeroes

def sample : List String :=
  "L68 L30 R48 R1000 L5 R60 L55 L1 L99 R14 L82".splitOn " "

#eval parse sample           -- hover or look in the Infoview
#guard part1 (parse sample) == 4    -- a test: it's a compile error if this is false
#guard part2 (parse sample) == 16

/-- The bonus, and the reason Lean exists: a *proof* that the dial always stays on
0..99, for every possible position and turn, not just the ones we tested.
`omega` is a tactic that knows integer arithmetic, including `% 100`. -/
theorem turn_on_dial (pos : Int) (t : Turn) : 0 ≤ turn pos t ∧ turn pos t < 100 := by
  unfold turn
  split <;> omega

end Dial2025
