"""Forty cycles of a PCR in twelve glasses: a ladder of known starts, from 5000 to 500,000,000 copies, each in two glasses.

usage:
  python3 -I fetch.py --check   check the two tables and compute the ladder again, without the network
  python3 -I fetch.py FOLDER    get the table of the paper again into FOLDER and compare it with ours
"""

import csv
import hashlib
import math
import os
import struct
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://journals.plos.org/plosone/article/file?type=supplementary&id=info:doi/10.1371/journal.pone.0012355.s004"
RAW, DIGEST = "s004.xls", "09ea104abdccd3d5132771543778bee3eb7d939d21efd71d71cac97d243d0143"
LINE = 0.1                               # the height of the line that the authors chose
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read():
    with open(os.path.join(HERE, "extract", "curves.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    with open(os.path.join(HERE, "extract", "glasses.csv"), newline="", encoding="utf-8") as f:
        glasses = [(r["glass"], int(r["copies"]), float(r["crossing_of_the_authors"])) for r in csv.DictReader(f)]
    return rows[0][1:], [[float(a) for a in r] for r in rows[1:]], glasses


def ground(light):
    """The light of a glass before the growth: the lowest mean of five cycles that follow each other."""
    return min(sum(light[i:i + 5]) / 5 for i in range(1, len(light) - 4))


def crossing(light, line):
    """The cycle in which the light above the ground crosses the line, read on a straight piece between two cycles."""
    up = [a - ground(light) for a in light]
    i = next(i for i in range(5, len(up)) if up[i - 1] <= line < up[i])
    return i + (line - up[i - 1]) / (up[i] - up[i - 1])


def straight(xs, ys):
    """Slope of the best straight line."""
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sum((x - mx) ** 2 for x in xs)


def check():
    names, rows, glasses = read()
    if len(rows) != 40 or [r[0] for r in rows] != list(range(1, 41)) or names != [g[0] for g in glasses] or len(names) != 12:
        fault("there are not 40 cycles and 12 glasses")
    logs = [math.log10(g[1]) for g in glasses]
    lights = [[r[k + 1] for r in rows] for k in range(12)]
    for line in (LINE / 2, LINE, 2 * LINE):
        cycles = [crossing(light, line) for light in lights]
        slope = straight(logs, cycles)
        print(f"line at {line}: " + " ".join(f"{c:.2f}" for c in cycles) + f"; slope {slope:.2f}, yield {10 ** (-1 / slope) - 1:.2f}")
        if line == LINE and max(abs(c - g[2]) for c, g in zip(cycles, glasses, strict=True)) > 0.2:
            fault("a crossing point lies more than 0.2 cycles from that of the authors")


def table(raw):
    """The cells with numbers of an old .xls file: (sheet, row, column) -> value."""
    size = 1 << struct.unpack_from("<H", raw, 30)[0]
    tables, first = struct.unpack_from("<II", raw, 44)

    def sector(i):
        return raw[(i + 1) * size:(i + 2) * size]

    following = []
    for i in struct.unpack_from(f"<{tables}I", raw, 76):
        following += struct.unpack(f"<{size // 4}I", sector(i))

    def chain(i):
        out = b""
        while i < 0xFFFFFFFA:
            out, i = out + sector(i), following[i]
        return out

    folder, book = chain(first), b""
    for k in range(0, len(folder), 128):
        if folder[k:k + 64].decode("utf-16le").rstrip("\0") in ("Workbook", "Book"):
            book = chain(struct.unpack_from("<I", folder, k + 116)[0])

    def short(v):
        x = float(struct.unpack("<i", struct.pack("<I", v))[0] >> 2) if v & 2 else struct.unpack("<d", bytes(4) + struct.pack("<I", v & 0xFFFFFFFC))[0]
        return x / 100 if v & 1 else x

    at, sheet, out = 0, -1, {}
    while at + 4 <= len(book):
        kind, length = struct.unpack_from("<HH", book, at)
        d, at = book[at + 4:at + 4 + length], at + 4 + length
        if kind == 0x809:
            sheet += 1
        elif kind == 0x203:
            r, c, _, v = struct.unpack("<HHHd", d)
            out[sheet, r, c] = v
        elif kind == 0x27E:
            r, c, _, v = struct.unpack("<HHHI", d)
            out[sheet, r, c] = short(v)
        elif kind == 0xBD:
            r, c = struct.unpack_from("<HH", d)
            for k in range((length - 6) // 6):
                out[sheet, r, c + k] = short(struct.unpack_from("<I", d, 6 + 6 * k)[0])
    return out


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, RAW)
    if not os.path.exists(path):
        request = urllib.request.Request(PAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(path, "rb") as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != DIGEST:
        fault("the file is not the one that we read")
    cells = table(raw)
    ours = read()[1]
    if [[f"{cells[1, r, c]:.5f}" for c in range(1, 13)] for r in range(1, 41)] != [[f"{a:.5f}" for a in row[1:]] for row in ours]:
        fault("the numbers are not those of our table")
    print("compared with the file of the paper")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
