"""F4, Chapter 3, fig:sal-dominoes. Four pieces of the domino game in a line, with the three salts between them."""

from math import gcd

from _f4_tags import COUNT, MINUS, PLUS, page, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el

ION = {"Na": ("Na", 1), "Cl": ("Cl", -1), "Al": ("Al", 3), "Ca": ("Ca", 2), "PO4": ("PO_4", -3), "S": ("S", -2), "Fe": ("Fe", 3)}
LINE = (("Na", "Cl"), ("Al", "Ca"), ("PO4", "S"), ("Fe", "Na"))
SALTS = ((r"\mathrm{AlCl_3}", "aluminium chloride"), (r"\mathrm{Ca_3(PO_4)_2}", "calcium phosphate"),
         (r"\mathrm{Fe_2S_3}", "iron(III) sulfide"))


def points(a, b):
    """The number of ions in the smallest formula of two ions with opposite signs."""
    p, q = ION[a][1], ION[b][1]
    assert p * q < 0
    return (abs(p) + abs(q)) // gcd(p, q)


SCORE = [points(a[1], b[0]) for a, b in zip(LINE, LINE[1:])]
assert SCORE == [4, 5, 5]


@figure("f4-03-ion-dominoes", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four domino pieces in a line: Na plus and Cl minus; Al three plus and Ca two plus; phosphate three minus and "
            "sulfide two minus; Fe three plus and Na plus. Under the three joints stand aluminium chloride, AlCl3, 4 points; "
            "calcium phosphate, Ca3(PO4)2, 5 points; iron(III) sulfide, Fe2S3, 5 points.")
def ion_dominoes(c):
    page(c, FULL, 1.75)
    w, h, gap, x0, y0 = 1.55, 1.15, 0.12, 0.35, 2.95
    joints = []
    for k, piece in enumerate(LINE):
        x = x0 + k * (2 * w + gap)
        for j, name in enumerate(piece):
            sym, z = ION[name]
            c.polygon([(x + j * w, y0), (x + (j + 1) * w, y0), (x + (j + 1) * w, y0 + h), (x + j * w, y0 + h)],
                      fill=tint(PLUS if z > 0 else MINUS, 0.88), color="muted", width=0.6)
            c.label((x + (j + 0.5) * w, y0 + h / 2), el.formula(sym, z), pos="center")
        c.rounded_rect(x, y0, x + 2 * w, y0 + h, 0.1, width=1.5, color="ink")
        joints.append(x + 2 * w + gap / 2)
    for x, (tex, words), n in zip(joints, SALTS, SCORE):
        c.path([(x - w + 0.1, y0 - 0.15), (x - w + 0.1, y0 - 0.35), (x + w - 0.1, y0 - 0.35), (x + w - 0.1, y0 - 0.15)], color="muted", width=0.9)
        c.label((x, y0 - 0.85), tex, pos="center")
        c.text((x, y0 - 1.45), r"\strut " + words)
        c.text((x, y0 - 2.05), rf"\strut {n} points", color=COUNT)
