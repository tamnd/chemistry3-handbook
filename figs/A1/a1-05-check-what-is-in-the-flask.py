"""A1, Chapter 5, fig:abt-check-flask. Four crowds from one titration of a weak acid with a strong base."""

from _a1_05 import STRUT, acid, grid_places, hydroxide, ion, page

from chb.figlib import FULL, figure

CROWDS = (("A", 20, 0), ("B", 0, 5), ("C", 40, 0), ("D", 3, 0))     # name, full circles of 40, hydroxide ions


@figure("a1-05-check-what-is-in-the-flask", size=(FULL, 1.75), aspect="auto", kind="particles",
        alt="Four boxes with 40 circles each. In A 20 circles are full and 20 open. In B all are open, with 5 dark dots between them. In C all are full. In D 3 are "
            "full and 37 are open.")
def crowds(c):
    page(c, FULL, 1.75)
    for k, (name, n, free) in enumerate(CROWDS):
        x = 0.1 + k * 3.35
        c.rounded_rect(x, 0.15, x + 3.1, 3.55, 0.1, color="#9AA3AF", width=0.8)
        spots = grid_places(40 + free, (x + 0.1, 0.25, x + 3.0, 3.45), seed=20 + k)
        for i, q in enumerate(spots):
            if i < free:
                hydroxide(c, q, 0.09)
            elif i < free + n:
                acid(c, q, 0.15)
            else:
                ion(c, q, 0.15)
        c.text((x + 1.55, 3.95), STRUT + name)
