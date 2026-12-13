"""Fridge-light one-liner: six-night log asymmetry, leftover, excuse, breakfast scapegoat, Mom adjudicates."""

import os

SCENE = "3:04 a.m. Six nights I lit Mom's rendang; 'saving it from spoiling,' he whispered. "
CONSEQUENCE = "He'll blame his sister at breakfast, but Mom asked who ate the first five."
ENTRY = SCENE + CONSEQUENCE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
