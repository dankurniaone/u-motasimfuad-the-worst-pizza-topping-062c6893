#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun one-liner entry.

Writes one line to /output/entry.txt: a sales pitch for the worst
pizza topping ever invented. Gate: UTF-8, 1-200 chars, single line.
"""

import argparse
import sys
from pathlib import Path

LINE = (
    "Introducing the Toothpaste and Orange Juice pizza: "
    "two things that were never meant to meet, now fused in mozzarella."
)

MAX_CHARS = 200


def check() -> tuple[bool, str]:
    """Validate the line against the gate. Returns (ok, report)."""
    chars = len(LINE)
    data = LINE.encode("utf-8")
    problems = []
    if not (1 <= chars <= MAX_CHARS):
        problems.append(f"length {chars} outside 1-{MAX_CHARS}")
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        problems.append("not a single clean line")
    if not LINE.strip():
        problems.append("line is only whitespace")
    report = (
        f"chars={chars} bytes={len(data)} words={len(LINE.split())} "
        f"gate=1-{MAX_CHARS} margin={MAX_CHARS - chars}"
    )
    if problems:
        return False, report + " FAIL: " + "; ".join(problems)
    return True, report + " VALID"


def write_entry(out: Path) -> None:
    """Write the line plus a trailing newline to the output file."""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


def self_test() -> bool:
    """Run the entry twice into temp files and compare byte for byte."""
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        a = Path(tmp) / "a.txt"
        b = Path(tmp) / "b.txt"
        write_entry(a)
        write_entry(b)
        return a.read_bytes() == b.read_bytes()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Worst pizza topping pitch.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the entry line",
    )
    parser.add_argument(
        "--check", action="store_true", help="validate the line and exit"
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="run twice and compare output bytes",
    )
    parser.add_argument(
        "--print-line",
        action="store_true",
        help="print the entry line to stdout and exit",
    )
    args = parser.parse_args(argv)

    if args.print_line:
        print(LINE)
        return 0
    if args.check:
        ok, report = check()
        print(report)
        return 0 if ok else 1
    if args.self_test:
        ok = self_test()
        print("self-test:", "byte-identical" if ok else "MISMATCH")
        return 0 if ok else 1

    ok, report = check()
    if not ok:
        print(report, file=sys.stderr)
        return 1
    write_entry(Path(args.output))
    print(f"wrote {args.output} ({report})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
