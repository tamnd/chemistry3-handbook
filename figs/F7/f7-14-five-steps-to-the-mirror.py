"""F7, Chapter 14, fig:flx-five-steps. A shortest way from 12+ to its mirror image."""

from _f7_14 import BLUE, ORANGE, RIGHT, WALK, five, name, page, places_of

from chb.figlib import FULL, figure


@figure("f7-14-five-steps-to-the-mirror", size=(FULL, 3.6), kind="molecule-3d",
        alt="Six models of phosphorus pentafluoride in two rows, each drawn upright with its axis. The forms are 12 plus, 45 minus, 13 minus, 24 plus, 35 minus and 12 minus. The arrows between them carry the pivots 3, 2, 5, 1 and 4.")
def walk(c):
    page(c, FULL, 3.6)
    for k, (form, pivot) in enumerate(WALK):
        x, y = 2.1 + 4.65 * (k % 3), 7.05 - 4.5 * (k // 3)
        order = places_of(form)
        five(c, (24, 16, 0.92, (x, y)), order=order, fills=(ORANGE, ORANGE, BLUE, BLUE, BLUE), r=0.27, ringed_at=order.index(pivot) + 1 if pivot else None)
        c.text((x, y - 2.0), name(form))
        if pivot:
            p, q = ((x + 1.95, y), (x + 2.8, y)) if k % 3 < 2 else ((x + 0.5, y - 2.4), (3.0, y - 2.4))
            c.arrow(p, q, color=RIGHT, width=1.8)
            c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 0.33) if k != 2 else (9.0, p[1] + 0.3), str(pivot), color=RIGHT, size="small")
