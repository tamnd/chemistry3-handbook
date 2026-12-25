"""B3, Chapter 1, fig:tfp-short-helix. The helix of the crystal 1BNA from the side and from above. The balls are the 22 phosphorus atoms, the bars join the two atoms C1' of a pair. Places in angstroms from data/B1/dodecamer/extract/places.csv; the axis goes up, and the middle is at 18.4. The moving figure is interactive/turn-short-helix."""

import csv
import itertools
import math
from pathlib import Path

from _b3 import DNA, PHOSPHORUS, page, tint
from _b3_01 import words
from chb.figlib import FULL, figure

ROWS = list(csv.DictReader((Path(__file__).resolve().parents[2] / "data" / "B1" / "dodecamer" / "extract" / "places.csv").open(encoding="utf-8")))
PLACE = {(r["strand"], int(r["number"]), r["atom"]): (float(r["y_A"]), float(r["z_A"]) - 18.4, float(r["x_A"])) for r in ROWS}


def places(strand, atom):
    return [PLACE[k] for k in sorted(PLACE) if k[0] == strand and k[2] == atom]


def look(c, x, y, scale, above):
    def at(p):
        u, v, w = p
        return (x + scale * u, y + scale * (-w if above else v), v if above else w)
    parts = []
    for strand, ink in (("A", DNA), ("B", tint(DNA, 0.45))):
        ways = [at(p) for p in places(strand, "P")]
        parts += [((a[2] + b[2]) / 2 - 0.5, "s", a, b, ink) for a, b in itertools.pairwise(ways)]
        parts += [(p[2], "p", p, None, ink) for p in ways]
    for a, b in zip(places("A", "C1'"), reversed(places("B", "C1'")), strict=True):
        a, b = at(a), at(b)
        parts.append(((a[2] + b[2]) / 2, "b", a, b, "#94A3B8"))
    for _, kind, a, b, ink in sorted(parts, key=lambda q: q[0]):
        if kind == "p":
            c.circle(a[:2], 1.55 * scale, fill=PHOSPHORUS, color="#7C2D12", width=0.7)
        else:
            c.segment(a[:2], b[:2], color="white", width=4.6)
            c.segment(a[:2], b[:2], color=ink, width=3.0 if kind == "b" else 2.4)


@figure("b3-01-turn-short-helix", size=(FULL, 3.4), aspect="auto", kind="molecule-3d",
        alt="A double helix of twelve pairs, on the left from the side and on the right along its axis. Orange balls for phosphorus follow two winding bands outside. From above they make a ring, and the grey bars of the pairs fill its middle.")
def turn_short_helix(c):
    page(c, FULL, 3.4)
    far = [math.hypot(p[0], p[2]) for s in "AB" for p in places(s, "P")]
    if len(far) != 22 or not 7.5 < min(far) < max(far) < 11.5:
        raise ValueError("the balls of the picture do not make a ring")
    look(c, 3.6, 4.35, 0.185, False)
    look(c, 9.9, 4.6, 0.25, True)
    words(c, 3.6, 0.3, "from the side")
    words(c, 9.9, 0.3, "along the axis")
    c.segment((0.3, 0.75), (0.3 + 1.85, 0.75), width=1.2)
    words(c, 0.3, 0.42, "1 nm", "right")
    c.segment((12.0 - 0.9, 0.95), (12.0 + 1.6 - 0.0, 0.95), width=1.2)
    words(c, 12.35, 0.62, "1 nm")
