"""B3, Chapter 13, fig:sqc-twelve-reads. Twelve reads over the letters 24,862 to 24,901 of the phage lambda, from data/B3/pore-reads/extract/stretch.csv."""

import csv
from pathlib import Path

from _b3 import WRONG
from _b3_01 import words
from _b3_12 import page
from _b3_13 import tiles
from chb.figlib import FULL, figure

DATA = Path(__file__).resolve().parents[2] / "data/B3/pore-reads/extract/stretch.csv"
TEXT, FIRST = "ATACCCATTGCTCACGAAAAAAAATGTCCTTGTCGATATA", 24862


@figure("b3-13-data-twelve-reads", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A table of letters. Above, the text of 40 letters in colour, with eight A side by side. Below it twelve rows of dots for the reads 8, 12, 14, 47, 64, 98, 104, 105, 108, 115, 142 and 156. Row 8 has many red letters. In most rows the errors gather around the eight A, mostly as dashes. Row 14 has only dots.")
def twelve_reads(c):
    page(c, FULL, 2.9)
    x, s, top = 1.9, 0.288, 6.85
    c.polygon([(x + 16 * s, 0.1), (x + 24 * s, 0.1), (x + 24 * s, top + 0.25), (x + 16 * s, top + 0.25)], fill="#FEF3C7", color=None)
    tiles(c, x, top, TEXT, s)
    words(c, x - 0.15, top, "text", "left")
    for k in (0, 10, 20, 30, 39):
        words(c, x + (k + 0.5) * s, top + 0.42, f"{FIRST + k:,}", colour="mutedtext")
    with DATA.open() as f:
        rows = list(csv.DictReader(f))
    for r, line in enumerate(rows):
        y, k, more = top - 0.62 - 0.51 * r, 0, ""
        words(c, x - 0.15, y, "read " + line["read"], "left")
        for a in line["row"] + "|":
            if a.islower():
                more += a.upper()
                continue
            if more:
                c.text((x + k * s, y + 0.2), rf"\footnotesize {more}", pos="center", gap=0, color="ink")
                more = ""
            if a == "|":
                break
            u = x + (k + 0.5) * s
            if a == "-":
                c.segment((u - 0.1, y), (u + 0.1, y), color=WRONG, width=1.8)
            elif a == TEXT[k]:
                c.circle((u, y - 0.03), 0.035, fill="#64748B", color=None)
            else:
                c.polygon([(u - s / 2, y - 0.2), (u + s / 2, y - 0.2), (u + s / 2, y + 0.2), (u - s / 2, y + 0.2)], fill=WRONG, color=None)
                words(c, u, y, a, colour="white")
            k += 1
        if k != 40:
            raise ValueError(f"read {line['read']} does not have 40 places")
