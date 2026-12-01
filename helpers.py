"""Tiny input readers. Paths are relative to this file, so they work from any cwd."""

from pathlib import Path

DATA = Path(__file__).parent / "data"


def read_text(name: str) -> str:
    """Whole file as one string, e.g. read_text("01-sample")."""
    return (DATA / f"{name}.txt").read_text()


def read_lines(name: str) -> list[str]:
    """One string per line, trailing newline dropped."""
    return read_text(name).splitlines()


def read_blocks(name: str) -> list[list[str]]:
    """Blank-line-separated chunks, each a list of lines."""
    return [block.splitlines() for block in read_text(name).strip().split("\n\n")]
