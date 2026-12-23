"""F4, Chapter 7, fig:arr-pair-tour. The three places where the outer electrons of acetic acid stand."""

import math

from _f4_arrows import outer
from _f4_tags import page

from chb.figlib import FULL, figure, molecules
from chb.molecule import molecule

H = 2.15
ACID = molecule({"smiles": "[H]C([H])([H])C(=O)O[H]", "formula": "C2H4O2",
                 "layout": {"xy": [[-1, 0], [0, 0], [0, 0.95], [0, -0.95], [1, 0], [1.5, 0.866], [1.5, -0.866], [2.5, -0.866]]}})


def ring(c, p, a, b, turn):
    """An ellipse round the point p, with its long axis turned by `turn` degrees."""
    t = math.radians(turn)
    pts = [(p[0] + a * math.cos(s) * math.cos(t) - b * math.sin(s) * math.sin(t),
            p[1] + a * math.cos(s) * math.sin(t) + b * math.sin(s) * math.cos(t)) for s in (math.pi * k / 36 for k in range(72))]
    c.path(pts, closed=True, color="accent", width=1.0)


@figure("f4-07-pair-tour", size=(FULL, H), aspect="auto", kind="structure",
        alt="A Lewis structure of acetic acid with all its pairs. Three places are marked: a lone pair of an oxygen atom, held by one atom; "
            "the second line of C=O, shared by two atoms; and the single line O-H, shared by two atoms.")
def pair_tour(c):
    page(c, FULL, H)
    assert outer(ACID) == 24 and sum(b.order for b in ACID.bonds) + 4 == 12
    d = molecules._place(c, 0.35, 2.75, lambda cc, p: molecules.lewis(cc, ACID, at=p, bond=1.45))
    pair = max(d.pairs[5], key=lambda p: p[0])
    out = (pair - d.at[5]) / math.hypot(*(pair - d.at[5]))
    ring(c, pair + 0.03 * out, 0.24, 0.13, 90 + math.degrees(math.atan2(out[1], out[0])))
    lines = {(5, 6): [], (7, 8): []}
    for p, q, i, j in d.segments:
        if (i + 1, j + 1) in lines:
            lines[i + 1, j + 1].append((p, q))
    (double,), (single,) = lines[5, 6], lines[7, 8]
    beside = 0.5 * molecules.OFFSET * 1.45                   # half the distance of the two lines of a double bond
    second = [p + [beside * math.cos(math.radians(-30)), beside * math.sin(math.radians(-30))] for p in double]
    for s in (second, single):
        c.segment(*s, color="accent", width=2.2)
    x = 7.6
    marks = ((pair + 0.2 * out, 4.55, "a lone pair", "one atom holds it"),
             ((second[0] + second[1]) / 2 + [0.1, 0], 2.95, "the second line", "two atoms share it as well"),
             ((single[0] + single[1]) / 2 + [0.05, -0.1], 0.95, "a single line", "two atoms share it"))
    for p, y, name, words in marks:
        c.segment(p, (x - 0.15, y), color="muted", width=0.6)
        c.text((x, y), name, pos="right", gap=0, color="accent")
        c.text((x, y - 0.46), words, pos="right", gap=0, color="muted")
