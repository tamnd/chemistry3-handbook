"""F4, Chapter 3, fig:sal-ferrous. The four old names of the ions of iron and copper with the Stock names."""

from _f4_tags import COUNT, MARK, page, tag

from chb.figlib import WIDE, figure
from chb.figlib import elements as el

ROWS = (("lower", ("ferr", "ous", "Fe", 2, "iron(II)"), ("cupr", "ous", "Cu", 1, "copper(I)")),
        ("higher", ("ferr", "ic", "Fe", 3, "iron(III)"), ("cupr", "ic", "Cu", 2, "copper(II)")))


@figure("f4-03-ferrous-ferric", size=(WIDE, 1.3), aspect="auto", kind="story",
        alt="Four old names in two rows. The lower charge: ferrous is iron(II), two positive charges, and cuprous is "
            "copper(I), one positive charge. The higher charge: ferric is iron(III), three positive charges, and cupric "
            "is copper(II), two positive charges.")
def ferrous_ferric(c):
    page(c, WIDE, 1.3)
    for k, (words, *pair) in enumerate(ROWS):
        y = 1.85 - 1.2 * k
        c.text((0.1, y + 0.31), r"\strut " + words, pos="right", gap=0, color="muted")
        for i, (stem, end, sym, q, new) in enumerate(pair):
            x = 1.65 + 4.7 * i
            u = tag(c, x, y, stem, 0.85, None)
            tag(c, u, y, end, 0.75, MARK if end == "ous" else COUNT)
            c.label((x + 2.1, y + 0.33), el.formula(sym, q), pos="center")
            c.text((x + 2.6, y + 0.31), r"\strut " + new, pos="right", gap=0)
