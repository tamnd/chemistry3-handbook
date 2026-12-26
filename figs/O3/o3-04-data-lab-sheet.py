"""O3, Chapter 4, fig:sup-lab-sheet. The empty sheet for the three orders."""

from _o3_04 import GREY, page, tint, words

from chb.figlib import FULL, figure

H = 3.05


@figure("o3-04-data-lab-sheet", size=(FULL, H), kind="graph",
        alt="An empty table with ten numbered lines and three columns: in water, in DMSO, in the gas. Line 1 is marked as the best acid, line 10 as the weakest.")
def sheet(c):
    page(c, FULL, H)
    xs, top, step = (3.0, 6.4, 9.8, 13.2), 6.85, 0.64
    for k, t in enumerate(("in water", "in DMSO", "in the gas")):
        words(c, (xs[k] + xs[k + 1]) / 2, top + 0.4, t)
    for n in range(11):
        c.segment((xs[0], top - step * n), (xs[-1], top - step * n), color="ink" if n in (0, 10) else tint(GREY, 0.3), width=1.0 if n in (0, 10) else 0.6)
    for x in xs:
        c.segment((x, top), (x, top - 10 * step), color="ink" if x in (xs[0], xs[-1]) else GREY, width=0.9)
    for n in range(10):
        words(c, 2.75, top - step * (n + 0.5), f"{n + 1}", pos="left")
    words(c, 2.15, top - 0.5 * step, "best acid", GREY, "left")
    words(c, 2.15, top - 9.5 * step, "weakest acid", GREY, "left")
