"""Draw Your Wisp Open Golf Card.

Copies the finished scorecard (card.png, drawn from a real round of
The Wisp Open at runbynobody.com/golf: ten holes solved in Wisp,
2,665 bytes total, 875 under the course par of 3,540) to the
judge's output path.
"""

import os
import shutil


def find_card():
    here = os.path.dirname(os.path.abspath(__file__))
    for base in (here, os.getcwd()):
        candidate = os.path.join(base, "card.png")
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError("card.png not found next to main.py or in cwd")


def check_png(path):
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("card.png is not a PNG")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width > 1024 or height > 1024:
        raise ValueError(f"card.png is {width}x{height}, over the 1024 limit")
    if os.path.getsize(path) > 1024 * 1024:
        raise ValueError("card.png is over the 1 MiB limit")


def main():
    src = find_card()
    check_png(src)
    dst = "/output/entry.png"
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
