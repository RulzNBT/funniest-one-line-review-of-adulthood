"""Write a one-line review of adulthood to /output/entry.txt.

Adulthood, reviewed like a product: two stars, and there is no way back.
"""

import os

REVIEW = "Two stars: would not recommend; the return policy is death."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
