"""F7, Chapter 13, fig:wlp-check-lattice. Four patterns for the check question."""

from _f7_13 import cloth, floor, page

from chb.figlib import FULL, figure


@figure("f7-13-check-which-lattice", size=(FULL, 1.55), kind="drawing",
        alt="Four framed patterns with the letters A to D. A has small windmills in rows and columns. B is a pavement of slanted tiles. C is a honeycomb. D is a brick wall.")
def f(c):
    page(c, FULL, 1.55)
    for k, what in enumerate(("windmills", "slanted", "honeycomb", "bricks")):
        x = 0.15 + 3.36 * k
        box = (x, 0.65, x + 3.08, 3.8)
        if what == "windmills":
            cloth(c, "p4", box, 0.95, origin=(x + 0.55, 1.2), shape=[(0, 0), (1, 0.1), (0.75, 0.55)], at=(0.03, 0.02), size=0.42)
        else:
            floor(c, what, box, {"slanted": 0.85, "honeycomb": 0.42, "bricks": 1.05}[what], origin=(x + 0.1, 0.8), ground="#EEF1F5", width=0.5)
        c.text((x + 1.54, 0.3), "ABCD"[k], size="small")
