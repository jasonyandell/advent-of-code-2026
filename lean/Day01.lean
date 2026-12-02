import Std.Data.HashMap
import Aoc
open Aoc
open Std

def parse (lines : List String) : List Nat  :=
  lines.map String.toNat!

def count (data: List Nat) : HashMap Nat Nat :=
  data.foldl addOne {}
where
  addOne state x :=
    let currOrZero := state.getD x 0 -- state[x] ?? 0
    state.insert x (currOrZero+1)

def byFrequency (counts : HashMap Nat Nat) : List Nat :=
  counts.toList
    |>.mergeSort fewerFirst -- order by second member of tuple
    |>.map Prod.fst -- return first member of tuple
where
  fewerFirst (a b) : Bool := a.2 <= b.2

def product (xs : List Nat) := xs.foldl Nat.mul 1

def productOfDooDads (data : List Nat) (choose : List Nat → List Nat) :=
  data
    |> count       -- [(input, frequency), ...]
    |> byFrequency -- ordered
    |> choose      -- first or last 3
    |> product     -- multiplied together

def part1 (data : List Nat) : Nat :=
  productOfDooDads data (·.take 3)

def part2 (data : List Nat) : Nat :=
  let last3 := (fun x => x.drop (x.length - 3))
  productOfDooDads data last3


def main : IO Unit := do
  let sample := parse (← readLines "01-sample")
  IO.println s!"p1 sample: {part1 sample}"
  let real := parse (← readLines "01")
  IO.println s!"p1: {part1 real}"
  IO.println s!"p2 sample: {part2 sample}"
  IO.println s!"p2: {part2 real}"
