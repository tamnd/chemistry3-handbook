"""P2, Chapter 7, fig:cat-surface-steps. Carbon monoxide and oxygen on a metal, seen from the side: land, split, meet, leave.

Each panel has the same atoms: two molecules of CO and one of O2, or what they have become."""

from _p2_07 import MARK

from chb.figlib import FULL, elements, figure

COLOURS = "real"
N, R = 8, 0.5
METAL = "#9AA3A8"
TOP = 0.93                                             # how high a small atom sits over the row of the metal


def row(c):
    for y, k in ((-0.87, 0.5), (0, 0)):
        for i in range(N - (1 if k else 0)):
            c.circle((i + k, y), R, color="ink", width=0.5, fill=METAL)


def molecule(c, atoms):
    pts = [(x, y) for _, x, y in atoms]
    for p, q in zip(pts, pts[1:], strict=False):
        c.segment(p, q, width=2.2)
    for s, x, y in atoms:
        elements.atom(c, (x, y), s, 0.40, "symbol", size="scriptsize")


def standing(x, up=0.0):
    return [("C", x, TOP + up), ("O", x, TOP + 1.0 + up)]


STEPS = {
    "land": [standing(1, 1.9), standing(6, 1.9), [("O", 3.0, TOP + 1.9), ("O", 4.0, TOP + 1.9)]],
    "split": [standing(1), standing(6), [("O", 3, TOP)], [("O", 4, TOP)]],
    "meet": [[("C", 2.0, TOP + 0.1), ("O", 1.45, TOP + 0.95)], [("O", 3.0, TOP)],
             [("C", 5.0, TOP + 0.1), ("O", 5.55, TOP + 0.95)], [("O", 4.0, TOP)]],
    "leave": [[("O", x - 0.95, TOP + 2.2), ("C", x, TOP + 2.2), ("O", x + 0.95, TOP + 2.2)] for x in (1.6, 5.4)],
}
for _atoms in STEPS.values():
    _all = [s for m in _atoms for s, _, _ in m]
    assert _all.count("C") == 2 and _all.count("O") == 4


@figure("p2-07-surface-steps", size=(FULL, 1.9), panels=4, kind="particles",
        alt="Four pictures of a row of metal atoms from the side. 1: two molecules of carbon monoxide and one of oxygen come down. "
            "2: the two CO stand on the metal with the carbon down, and the oxygen has split into two atoms on neighbouring "
            "places. 3: each CO has moved beside an oxygen atom. 4: two molecules of carbon dioxide go up, and the metal is empty.")
def surface_steps(*panels):
    for c, (name, molecules) in zip(panels, STEPS.items(), strict=True):
        c.path([(-0.6, -1.5), (N - 0.4, -1.5), (N - 0.4, 5.2), (-0.6, 5.2)], closed=True, color=None, fill="white", layer=0)
        row(c)
        for m in molecules:
            molecule(c, m)
        if name in ("land", "leave"):
            for x in ((1, 3.5, 6) if name == "land" else (1.6, 5.4)):
                lo, hi = (TOP + 0.55, TOP + 1.35) if name == "land" else (TOP + 0.6, TOP + 1.6)
                a, b = ((x, hi), (x, lo)) if name == "land" else ((x, lo), (x, hi))
                c.arrow(a, b, color=MARK, width=1.1)
        c.caption = name
