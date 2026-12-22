"""P1, Chapter 9, fig:bon-summary-three-views. Salt, copper and wax after the blow, in three views."""

from _p1_09 import COPPER, PULL, anion, block, cation, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

ROWS = (9.4, 5.6, 1.8)                                 # the heights of the three solids
WAX = "#EBD9A6"


def chain(c, x, y, n=9, step=0.72, high=0.42):
    """A long molecule of wax: only its carbon atoms, as a zigzag line."""
    points = [(x + step * i, y + (high if i % 2 else 0)) for i in range(n)]
    c.path(points, width=5.0, color=tint(WAX, 0.1))
    c.path(points, width=1.2)


@figure("p1-09-summary-three-views", size=(FULL, 3.1), panels=3, kind="three-views",
        alt="Three solids after one blow, in three views. Salt lies in blocks with flat sides; its particles are ions "
            "with signs in turn; its symbols are NaCl, one to one. Copper is flat and in one piece; its particles are "
            "cores in rows with loose electrons; its symbol is Cu. Wax has a dent; its particles are long molecules "
            "side by side; its symbols are C25H52, one molecule.")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=12.0)
    top, mid, low = ROWS
    for x, y, w, h in ((3.6, 0.0, 1.5, 1.4), (1.6, 0.1, 1.2, 1.5), (6.2, 0.1, 1.0, 0.9), (2.7, -1.1, 0.9, 0.8), (5.0, -1.1, 1.3, 0.9), (7.4, -0.9, 0.7, 0.7)):
        block(see, x, top + y, w, h)
    see.path([(1.0, mid + 0.3), (3.6, mid + 0.3), (4.1, mid + 0.75), (5.9, mid + 0.75), (6.4, mid + 0.3), (9.0, mid + 0.3), (9.0, mid - 0.3),
              (6.4, mid - 0.3), (5.9, mid - 0.75), (4.1, mid - 0.75), (3.6, mid - 0.3), (1.0, mid - 0.3)], closed=True,
             fill=tint(COPPER, 0.2), width=0.8)
    see.path([(1.2, low + 0.75), (4.0, low + 0.75), (4.15, low + 0.05), (5.85, low + 0.05), (6.0, low + 0.75), (8.8, low + 0.75),
              (8.8, low - 0.8), (1.2, low - 0.8)], closed=True, fill=WAX, width=0.8)
    for i in range(7):
        for j in range(3):
            (cation if (i + j) % 2 else anion)(do, 1.4 + 1.2 * i, top - 1.15 + 1.15 * j, r=0.46 if (i + j) % 2 else 0.62, show="none")
            do.label((1.4 + 1.2 * i, top - 1.15 + 1.15 * j), "+" if (i + j) % 2 else "-", pos="center", size="scriptsize")
    do.polygon([(0.7, mid - 1.45), (9.3, mid - 1.45), (9.3, mid + 1.45), (0.7, mid + 1.45)], fill=tint(PULL, 0.88), color="muted", width=0.5)
    for j in range(2):
        for i in range(5 - j):
            el.atom(do, (1.7 + 1.65 * i + 0.82 * j, mid - 0.72 + 1.43 * j), "Cu", r=0.5, show="none")
            do.label((1.7 + 1.65 * i + 0.82 * j, mid - 0.72 + 1.43 * j), "+", pos="center", size="scriptsize")
    for x, y in ((2.55, -0.85), (4.2, -0.6), (5.8, -0.95), (7.5, -0.7), (1.35, 0.6), (3.35, 0.95), (5.0, 0.7), (6.6, 0.55), (8.6, 0.8)):
        do.point((x, mid + y), r=1.5, color=PULL)
    for y, x in ((-1.25, 1.2), (-0.25, 2.6), (0.75, 1.5)):
        chain(do, x, low + y)
    for y, name, words in ((top, r"\mathrm{NaCl(s)}", "one ion for one ion"), (mid, r"\mathrm{Cu(s)}", "cores and a pool"),
                           (low, r"\mathrm{C_{25}H_{52}(s)}", "one whole molecule")):
        symbols.label((5, y + 0.45), name, pos="center")
        symbols.text((5, y - 0.85), words, pos="center", color="muted", size="footnotesize")
