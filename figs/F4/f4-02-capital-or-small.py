"""F4, Chapter 2, fig:sym-capital. Co is a metal with one kind of atom, and CO a gas whose molecules have two."""

from _f4_signs import STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f4-02-capital-or-small", size=(FULL, 1.95), aspect="auto", kind="particles",
        alt="Two boxes. On the left, under Co, rows of equal balls that touch: cobalt, a metal. On the right, under CO, seven pairs of "
            "a carbon ball and an oxygen ball, far apart: carbon monoxide, a poisonous gas.")
def capital_or_small(c):
    page(c, FULL, 1.95)
    left = ch.box(c, 0.6, 0.95, 5.9, 3.95)
    ch.fill(c, left, {"Co": 24}, r=0.38, state="solid", show="symbol")
    right = ch.box(c, 7.56, 0.95, 12.86, 3.95)
    ch.fill(c, right, {"CO": 7}, r=0.3, show="symbol", seed=4)
    for x, f, words in ((3.25, "Co", "cobalt, a metal"), (10.21, "CO", "carbon monoxide, a poisonous gas")):
        c.label((x, 4.45), ch.tex(f), pos="center", size="Large")
        c.text((x, 0.42), STRUT + words)
