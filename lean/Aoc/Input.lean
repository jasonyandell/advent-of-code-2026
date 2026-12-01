/-! Input readers, the Lean twin of `helpers.py`. Files live in the shared `data/` folder. -/

namespace Aoc

/-- Find `data/<name>.txt` whether we run from the repo root or from `lean/`. -/
def dataPath (name : String) : IO System.FilePath := do
  for dir in ["data", "../data"] do
    let path := System.FilePath.mk dir / s!"{name}.txt"
    if ← path.pathExists then return path
  throw <| IO.userError s!"can't find data/{name}.txt"

/-- Whole file as one string. -/
def readText (name : String) : IO String := do
  IO.FS.readFile (← dataPath name)

/-- One string per line, like Python's `splitlines()`. -/
def readLines (name : String) : IO (List String) := do
  let lines := (← readText name).splitOn "\n"
  -- a trailing newline leaves one empty string at the end; drop it
  return if lines.getLast? == some "" then lines.dropLast else lines

end Aoc
