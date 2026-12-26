"""F7, Chapter 13, fig:wlp-error-atoms. The corners of a honeycomb are two kinds of places."""

from _f7_13 import RIGHT, WRONG, honey, page

from chb.figlib import FULL, figure


@figure("f7-13-error-lattice-is-atoms", size=(FULL, 2.45), kind="drawing",
        alt="On the left a honeycomb with an atom on each corner. An arrow from an atom to its neighbour is marked as wrong. On the right the atoms have two colours, and arrows join only atoms of one colour. They are marked as right.")
def f(c):
    page(c, FULL, 2.45)
    for x, two in ((0.15, False), (6.95, True)):
        box = (x, 0.75, x + 6.35, 6.0)
        dark, pale, bonds = honey(box, 0.72, (x + 1.1, 2.25))
        for p, q in bonds:
            c.segment(p, q, color="light", width=2.6)
        for p in dark:
            c.circle(p, 0.17, color="ink", fill="#475569", width=0.7)
        for p in pale:
            c.circle(p, 0.17, color="ink", fill="#FDE68A" if two else "#475569", width=0.7)
        p = min(dark, key=lambda q: abs(q[0] - x - 2.6) + abs(q[1] - 3.2))
        if two:
            for s in ((0.72 * 3 ** 0.5, 0.0), (0.72 * 3 ** 0.5 / 2, 1.08)):
                c.arrow(p, (p[0] + s[0], p[1] + s[1]), color=RIGHT, width=2.2)
        else:
            c.arrow(p, (p[0], p[1] + 0.72), color=WRONG, width=2.2)
            c.text((p[0] - 0.62, p[1] + 0.33), "no step", size="small", color=WRONG)
        c.text((x + 3.17, 0.35), "steps join atoms of one kind" if two else "a neighbour above or one below", size="small")
