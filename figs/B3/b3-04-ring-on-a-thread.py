"""B3, Chapter 4, fig:rpl-ring. The ring of E. coli on a piece of DNA, entry 3BEP (Georgescu 2008): the alpha carbon of each amino acid as a bead, from data/B3/copying-machines/extract/ring.csv; the axis of the ring is z."""

import csv
import itertools
import math
from pathlib import Path

from _b3 import DNA, EDGE, page, tint
from _b3_01 import words
from chb.figlib import FULL, figure

ROWS = list(csv.DictReader((Path(__file__).resolve().parents[2] / "data" / "B3" / "copying-machines" / "extract" / "ring.csv").open(encoding="utf-8")))
HALVES = {"A": "#0F6868", "B": "#C2873B"}
WAY = {k: [(int(r["number"]), (float(r["x_A"]), float(r["y_A"]), float(r["z_A"]))) for r in ROWS if r["chain"] == k and r["atom"] == a] for k, a in (("A", "CA"), ("B", "CA"), ("C", "P"), ("D", "P"))}
SUGARS = {(r["chain"], int(r["number"])): (float(r["x_A"]), float(r["y_A"]), float(r["z_A"])) for r in ROWS if r["atom"] == "C1'"}


def look(c, x, y, s, side):
    def at(p):
        return (x + s * p[2], y + s * p[1], -p[0]) if side else (x + s * p[0], y + s * p[1], p[2])
    parts = []
    for k, way in WAY.items():
        ink = HALVES.get(k, DNA)
        for (m, p), (n, q) in itertools.pairwise(way):
            if n - m == 1:
                a, b = at(p), at(q)
                parts.append(((a[2] + b[2]) / 2 - 1, a, b, ink))
        parts += [(at(p)[2], at(p), None, ink) for _, p in way]
    near, far = max(t[0] for t in parts), min(t[0] for t in parts)
    for z, a, b, ink in sorted(parts, key=lambda t: t[0]):
        pale = 0.55 * (near - z) / (near - far)
        if b is None:
            c.circle(a[:2], (2.6 if ink == DNA else 1.75) * s, fill=tint(ink, pale), color=tint("#111827", 0.3 + pale), width=0.35)
        else:
            c.segment(a[:2], b[:2], color=tint(ink, pale), width=4.0 if ink == DNA else 1.6)


@figure("b3-04-ring-on-a-thread", size=(FULL, 2.95), aspect="auto", kind="molecule-3d",
        alt="A ring of many small beads in two halves, teal and brown, with a short dark blue helix in its hole. On the right the same ring from the side: it is flat, and the helix goes through it with a lean.")
def ring_on_a_thread(c):
    page(c, FULL, 2.95)
    if [len(WAY[k]) for k in "AB"] != [366, 366]:
        raise ValueError("a half of the ring has not 366 beads")
    if min(math.hypot(p[0], p[1]) for k in "AB" for _, p in WAY[k]) < 12:
        raise ValueError("the hole of the ring is narrower than the text says")
    s = 0.074
    look(c, 4.0, 4.1, s, False)
    look(c, 10.6, 4.1, s, True)
    words(c, 4.0, 0.3, "from the front")
    words(c, 10.6, 0.3, "from the side")
    c.segment((6.6, 0.75), (6.6 + 20 * s, 0.75), color=EDGE, width=1.2)
    words(c, 6.6, 0.3, "2 nm", "right")
