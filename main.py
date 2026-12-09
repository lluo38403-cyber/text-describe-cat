"""Describe Your Cat in One Line — make.fun bounty entry."""

import os

ENTRY = """My orange tabby treats the 4 a.m. hallway sprint as his shift, then clocks out by sleeping on my laptop keyboard like a manager who already filed my resignation."""


def main():
    if not ENTRY.strip():
        raise SystemExit("empty entry")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(ENTRY)
    print(ENTRY)
    print("done:", target, f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
