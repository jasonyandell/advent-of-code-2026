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

## The models (llms/): solving on their own
An experiment for a few days, open to any model in any harness (Claude Code, Codex, Gemini, ...).
Everyone uses Jason's AoC account through `fetch.py`, which never submits anything.

**The gate: a model may only work a day once Jason's account has both stars for it.**
`uv run fetch.py N --gate`: exit 0 = go, exit 1 = hands off. Check before reading the puzzle.

If you are a model working a day:
1. Your folder is `llms/<harness>-<model>/`, lowercase with dashes, e.g. `llms/claude-code-opus-5.5/`,
   `llms/codex-sol-6.2/`. Write only inside it.
2. Read the puzzle at https://adventofcode.com/2026/day/N. The input is `data/NN.txt`
   (`uv run fetch.py N` if it's missing).
3. Write `llms/<you>/day_NN.py`: Python standard library only, takes the input path as `sys.argv[1]`,
   prints the part 1 answer, then the part 2 answer, as its last two lines.
4. Grade with `uv run check.py <you> N`. It says right or wrong per part and logs to `llms/results.md`.
   Retrying is fine; every run is logged.
5. Keep `llms/<you>/NOTES.md`: one short entry per day, with what you tried, what went wrong, and how many checks it took.

Clean room. Don't read: Jason's `day_NN.py`, `lean/`, `TIL.md`, other models' folders,
`data/*-answers.txt`, or solutions on the web. Never print or log the session cookie.
