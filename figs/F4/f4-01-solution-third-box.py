"""F4, Chapter 1, fig:nam-third-box. Three formula units of sodium carbonate decahydrate (858.4 g/mol together), nearly the
same mass as the two boxes of fig:nam-ions."""

from _f4_names import BAKING, CRYSTALS, carbonate, page

from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"
assert abs(3 * CRYSTALS / (10 * BAKING) - 1) < 0.025


@figure("f4-01-solution-third-box", size=(4.6, 2.55), aspect="auto", kind="particles",
        alt="A box with the ions and the water of three formula units of washing soda crystals: 6 sodium ions, 3 carbonate ions and "
            "30 water molecules.")
def solution_third_box(c):
    page(c, 4.6, 2.55)
    x0, w = 0.15, 11.38
    c.polygon([(x0, 1.0), (x0 + w, 1.0), (x0 + w, 6.2), (x0, 6.2)], fill="white", color="muted", width=0.8)
    big = {1: "Na", 3: "C", 6: "Na", 9: "Na", 12: "C", 15: "Na", 20: "Na", 23: "C", 26: "Na"}
    n = {"Na": 0, "C": 0, "O": 0}
    for k in range(39):
        i, j = (k % 10, k // 10)
        x, y = x0 + 0.1 + (w - 0.2) * (i + 0.5 + 0.12 * (j % 2 - 0.5)) / 10, 1.68 + 1.27 * j
        kind = big.get(k, "O")
        n[kind] += 1
        if kind == "Na":
            el.atom(c, (x, y), "Na", r=0.36, charge=1, size="scriptsize")
        elif kind == "C":
            carbonate(c, x, y + 0.05, r=0.22)
        else:
            t = 1 if (i + 2 * j) % 3 else -1
            for d in (-0.19, 0.19):
                el.atom(c, (x + d, y - 0.15 * t), "H", r=0.12, show="mark")
            el.atom(c, (x, y), "O", r=0.2, show="mark")
    assert n == {"Na": 6, "C": 3, "O": 30}
    c.text((x0 + w / 2, 0.55), r"\strut crystals of washing soda: 6 Na$^+$, 3 CO$_3^{2-}$ and 30 H$_2$O")
