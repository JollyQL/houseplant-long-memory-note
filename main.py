"""Write the houseplant's one-line note to /output/entry.txt.

Gate: UTF-8 text of 1 to 200 characters. Polite on the surface,
cutting underneath, one concrete detail of plant life.
"""

import os

LINE = "Thank you for the two tablespoons in October. The brown leaf I've held up ever since is not a flag of surrender; it's a receipt."


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
