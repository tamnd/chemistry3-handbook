"""M2, Chapter 1, fig:cub-coordinates. The eight ions of the cube of salt as a list, and where they sit."""

from _m2_01 import FCC, FULL, W, Scene, page, panel, salt_sites
from chb.figlib import elements as el
from chb.figlib import figure, table

LIST = [(p, tuple((x + d) % 1 for x, d in zip(p, (0.5, 0, 0), strict=True))) for p in FCC]
assert len({q for row in LIST for q in row}) == 8


def show(p):
    return "$(" + ", ".join(r"\tfrac12" if x else "0" for x in p) + ")$"


@figure("m2-01-coordinates-of-salt", size=(FULL, 2.15), kind="crystal",
        alt="Left: the cube of salt with the four chloride ions and the four sodium ions of the list as coloured balls and all other ions pale. Right: a table with four rows. Chloride: 0 0 0; half half 0; half 0 half; 0 half half. Sodium: half 0 0; 0 half 0; 0 0 half; half half half.")
def f(c):
    page(c, FULL, 2.15)
    panel(c, 0.05, 0.1, 5.7, 5.35, k=0.95)
    s = Scene(c, (2.87, 2.72), 3.3, 22, 14)
    s.box()
    mine = {q for row in LIST for q in row}
    for p, e, _ in salt_sites():
        s.ball(p, e, 0.06 if e == "Na" else 0.085, show="none", pale=p not in mine)
    s.paint()
    t = table.Table(c, [[str(i + 1), show(a), show(b)] for i, (a, b) in enumerate(LIST)],
                    head=["point", r"Cl$^-$", r"Na$^+$"], widths=[1.4, 2.8, 2.8], height=0.82, at=(6.2, 4.85))
    t.tint(col=1, color=el.colour("Cl"))
    t.tint(col=2, color=el.colour("Na"))
    assert W > 13.3
