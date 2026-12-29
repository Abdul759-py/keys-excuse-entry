"""Write the one-sentence excuse to /output/entry.txt."""

import os

EXCUSE = (
    "We meant to wait by the door, but the junk drawer pulled us in and "
    "now we're spooning a dead AA battery and a coupon that expired in March."
)


def main():
    assert 1 <= len(EXCUSE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
