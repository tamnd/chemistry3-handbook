"""F6, Chapter 9, fig:crd-meyer-curve. Atomic volume against atomic weight, computed from the weights and densities of a table of 1897 (mendeleev1897)."""

from _f6_09 import FULL, GREY, SOURCE, dot, figure, page, rows, say

DATA = sorted(((float(r["weight_1897"]), float(r["weight_1897"]) / float(r["density"]), r["symbol"]) for r in rows("data/F6/atomic-volumes-1897/extract/volumes.csv")))
PEAKS = ("Li", "Na", "K", "Rb", "Cs")
NAMES = {"B": (0.05, -0.28), "Al": (0.0, -0.3), "Fe": (0, -0.28), "Zn": (0.12, -0.28), "Br": (-0.33, 0.05), "Ag": (0.05, -0.28), "I": (-0.25, 0.1), "Pt": (0, -0.28),
         "Pb": (-0.3, 0.1), "U": (0.1, -0.28), "Ca": (0.33, 0.05), "Sr": (0.33, 0.05), "Ba": (0.33, 0.05), "In": (-0.05, 0.28), "As": (-0.12, 0.3)}
assert len(DATA) == 63
X0, X1, Y0, Y1 = 1.35, 13.1, 1.0, 7.3


@figure("f6-09-volumes-of-meyer", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A line with peaks and valleys over the atomic weights from 7 to 240. The five peaks are lithium, sodium, potassium, rubidium and cesium, at about 12, 24, 45, 57 and 56 cubic centimetres. "
            "In the valleys lie boron, aluminium, iron, silver and platinum. The first waves are short and the later ones are long.")
def curve(c):
    page(c, FULL, 3.1)
    x, y = (lambda v: X0 + (X1 - X0) * v / 245), (lambda v: Y0 + (Y1 - Y0) * v / 75)
    c.segment((X0, Y0), (X1, Y0), color=GREY, width=1.1)
    c.segment((X0, Y0), (X0, Y1), color=GREY, width=1.1)
    for v in range(0, 241, 40):
        c.segment((x(v), Y0 - 0.08), (x(v), Y0), color=GREY, width=1.0)
        say(c, x(v), Y0 - 0.32, str(v), color=GREY)
    for v in range(0, 71, 10):
        c.segment((X0 - 0.08, y(v)), (X0, y(v)), color=GREY, width=1.0)
        say(c, X0 - 0.15, y(v), str(v), pos="left", color=GREY)
    say(c, (X0 + X1) / 2, 0.22, "atomic weight", color=GREY)
    say(c, X0 + 0.15, Y1 + 0.05, r"atomic volume in cm$^3$", pos="right", color=GREY)
    c.path([(x(w), y(v)) for w, v, _ in DATA], color="#9AA5B4", width=1.0)
    for w, v, s in DATA:
        dot(c, x(w), y(v), "computed", r=0.04)
        if s in PEAKS:
            c.circle((x(w), y(v)), 0.13, color=SOURCE, width=1.4)
            say(c, x(w), y(v) + 0.36, s, color=SOURCE, size="small")
        elif s in NAMES:
            say(c, x(w) + NAMES[s][0], y(v) + NAMES[s][1], s)
