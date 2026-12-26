"""B3, Chapter 4, fig:rpl-turn-place. The working place of the human DNA polymerase beta from the entry 2FMS (Batra 2006), places from data/B3/copying-machines/extract/pocket.csv in angstroms; the first axis goes from the 3' oxygen to the first phosphorus. The moving figure is interactive/turn-the-working-place."""

import csv
import math
from pathlib import Path

from _b3 import page
from _b3_01 import words
from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = [r for r in csv.DictReader((Path(__file__).resolve().parents[2] / "data" / "B3" / "copying-machines" / "extract" / "pocket.csv").open(encoding="utf-8")) if r["residue"] in ("DC", "DUP", "MG", "ASP")]
ATOMS = [(r["residue"], r["number"], r["atom"], (float(r["x_A"]), float(r["y_A"]), float(r["z_A"]))) for r in ROWS]
INKS = {"C": "#6B7280", "N": "#2563EB", "O": "#DC2626", "P": "#EA8A1F", "M": "#4D9A2A"}
SIZE = {"C": 0.36, "N": 0.38, "O": 0.40, "P": 0.52, "M": 0.80}
AT = {(n, a): p for _, n, a, p in ATOMS}


def bonds():
    for i, (_, m, a, p) in enumerate(ATOMS):
        for _, n, b, q in ATOMS[i + 1:]:
            if m == n and a != b and math.dist(p, q) < 1.95:
                yield p, q, False
            elif "MG" in (a, b) and a != b and math.dist(p, q) < 2.6:
                yield p, q, True


def look(c, x, y, scale, turn, tilt):
    ct, st, cu, su = math.cos(math.radians(turn)), math.sin(math.radians(turn)), math.cos(math.radians(tilt)), math.sin(math.radians(tilt))

    def at(p):
        u, w = p[0] * ct + p[2] * st, -p[0] * st + p[2] * ct
        return x + scale * u, y + scale * (p[1] * cu - w * su), p[1] * su + w * cu
    parts = []
    for p, q, loose in bonds():
        a, b = at(p), at(q)
        parts.append(((a[2] + b[2]) / 2, a, b, loose, None))
    for _, _, a, p in ATOMS:
        q = at(p)
        parts.append((q[2] + 0.3, q, None, False, a[0]))
    for _, a, b, loose, kind in sorted(parts, key=lambda t: t[0]):
        if kind:
            c.circle(a[:2], SIZE[kind] * scale, fill=INKS[kind], color="#1F2937", width=0.6)
        elif loose:
            c.segment(a[:2], b[:2], color="#4D7C0F", width=1.0, dash="dashed")
        else:
            c.segment(a[:2], b[:2], color="#1F2937", width=3.6)
            c.segment(a[:2], b[:2], color="#9CA3AF", width=2.4)
    return at


@figure("b3-04-turn-the-working-place", size=(FULL, 3.4), aspect="auto", kind="molecule-3d",
        alt="Balls and sticks. On the left the last letter of the strand, on the right the letter that comes, with its base above and its three phosphates below. Two green ions stand between them, held by three side chains. A second view looks along the line from oxygen to phosphorus.")
def working_place(c):
    page(c, FULL, 3.4)
    if abs(math.dist(AT["10", "O3'"], AT["338", "PA"]) - 3.4) > 0.05 or abs(math.dist(AT["339", "MG"], AT["340", "MG"]) - 3.4) > 0.1:
        raise ValueError("the distances of the text do not agree with the table")
    s = 0.49
    at = look(c, 4.5, 3.5, s, 0, 0)
    look(c, 10.6, 3.5, s, 90, 0)
    a, b = at(AT["10", "O3'"]), at(AT["338", "PA"])
    c.segment(a[:2], b[:2], color="#BE123C", width=1.6, dash="dashed")
    words(c, 1.0, 7.9, "end of the strand")
    words(c, 6.5, 8.1, "the new letter", "right")
    words(c, 7.35, 3.0, "phosphates", "right")
    p = at(AT["339", "MG"])
    words(c, p[0] + 0.55, p[1] - 0.95, "ions", "right", "#4D7C0F")
    words(c, 3.9, 0.3, "from the side")
    words(c, 10.9, 0.3, "along the line")
    c.segment((0.4, 0.75), (0.4 + 5 * s, 0.75), color="ink", width=1.2)
    words(c, 0.4, 0.3, "5 Å", "right")
