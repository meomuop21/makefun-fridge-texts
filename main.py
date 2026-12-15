"""Entry for make.fun bounty: The Fridge Texts at 3AM.

Writes one short line to entry.txt in $MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset): the text message a
fridge would send its owner at 3am. Deterministic, no input.
"""

import os

LINE = (
    "u up? it's 3am, you've opened me twice like new food might spawn, "
    "then just stood there eating shredded cheese by the handful in my "
    "light. the leftovers feel ignored. so do i."
)


def main() -> None:
    # Self-check mirroring the assumed one-liner gate (~200 chars max):
    # a single non-empty line, no embedded newline, within the limit.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line with no newline inside")
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} chars; must be 1-200")
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
