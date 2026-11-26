"""One funny line in the voice of a smug self-checkout machine."""

import os

LINE = "Twelve yoghurts and nothing else. No spoon, no plan, no vegetables \u2014 just twelve tubs of denial with a use-by date."
# Verified length: 115 characters (counted character by character).


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
