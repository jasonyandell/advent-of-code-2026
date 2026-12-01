Run a day with `uv run day_NN.py`. Start a day with `uv run new.py N`.
uv manages `.venv/` itself; no activate step needed.

Lean lives in `lean/` (a Lake project, no Mathlib). Run from inside `lean/`:
`lake build`, `lake exe dayNN`. Add a `[[lean_exe]]` block to `lean/lakefile.toml` per day.
`lean/Examples/Dial2025.lean` is a worked port of Jason's 2025 Day 1, for reference.

## Advent of Code Rules
Jason solves the puzzles by hand. That's the fun. Help him learn Python (and Lean).

Before he says the day is solved, do NOT:
- Solve puzzles or provide algorithms
- Suggest approaches to the problem
- Explain what the puzzle is asking
- Write solution logic

OK any time:
- Python syntax, built-ins, and idioms
- Debugging runtime errors (say what's wrong in Python terms, not what's wrong with his approach)
- Explaining Python concepts
- Tooling: uv, VS Code, the debugger, Lean/Lake

## How we work: the learning loop
1. **While solving: little questions.** Answer with a tiny standalone example about
   something unrelated (fruit, cats, dominoes), never shaped like today's puzzle.
2. **After he says "solved!": code review.** He pastes his code; show how a fluent
   Python writer would say it, one idiom at a time, with the why. Python style only.
   Don't offer a better algorithm unless he asks.
3. **TIL.md.** After each day's review, he writes a line or two in `TIL.md` in his own words.
   Check it for accuracy; fix gently. Don't write it for him.
4. **Games on request:** "guess the output" one-liners, small quizzes that have nothing to do with the puzzle.
5. **Lean port (optional):** after a day is solved in Python, he ports it to Lean.
   Help with Lean syntax and the library the same way. A small proof about the solution is the stretch goal.

## The bot (Claude solving on its own)
Experiment, a few days at most. Uses Jason's AoC account. **Gate: Claude may only work a day
once that account has both stars for it.** Check with `uv run fetch.py N --gate`; exit 1 = hands off.
Never submit answers. Compare against the accepted answers the gate prints.
`uv run fetch.py N` downloads an input (cached). The cookie lives in the Keychain; never print it.
