"""E1, Chapter 3, fig:tee-acid. Hydrogen ions at the edge of a crystal, in three pictures."""

from _e1 import page
from _e1_03 import STRUT, WATER, block, ion

from chb.figlib import FULL, figure


@figure("e1-03-acid-takes-hydroxide", size=(FULL, 2.2), kind="particles",
        alt="Three pictures of the edge of a crystal. One hydrogen ion comes to a hydroxide ion, and two come to a phosphate ion. Then water and dihydrogen phosphate leave. "
            "In the last picture calcium ions go into the water, and the edge has gaps.")
def acid(c):
    page(c, FULL, 2.2)
    for k, t in enumerate(("1  the acid comes", "2  two partners are lost", "3  the calcium follows")):
        x = 0.2 + 4.45 * k
        c.text((x + 0.05, 5.2), STRUT + t, pos="right", gap=0)
        block(c, x, 0.35, x + 4.15, 4.85, "", WATER, 0.88)
        for i, kind in enumerate(("PO4", "Ca", "PO4", "Ca")):
            ion(c, (x + 0.62 + 0.97 * i, 0.85), kind)
        top = (("Ca", "OH", "Ca", "PO4"), ("Ca", None, "Ca", None), (None, None, None, None))[k]
        for i, kind in enumerate(top):
            p = (x + 0.62 + 0.97 * i, 1.75)
            if kind:
                ion(c, p, kind)
            else:
                c.circle(p, 0.33, color="muted", width=0.7, dash="dotted")
    for a, b in (((1.35, 3.6), (1.68, 2.3)), ((3.05, 3.95), (3.6, 2.35)), ((3.85, 3.4), (3.8, 2.35))):
        ion(c, a, "H")
        d = ((b[0] - a[0]), (b[1] - a[1]))
        n = (d[0] ** 2 + d[1] ** 2) ** 0.5
        c.arrow((a[0] + 0.34 * d[0] / n, a[1] + 0.34 * d[1] / n), b, width=1.0)
    x = 4.65
    for p, q, kind in (((x + 1.59, 2.2), (x + 1.3, 3.35), "H2O"), ((x + 3.53, 2.2), (x + 3.2, 3.2), "H2PO4")):
        c.arrow(p, q, width=1.0)
        ion(c, (q[0] - 0.05, q[1] + 0.6), kind, r=0.42 if kind == "H2O" else 0.62)
    x = 9.1
    for p, q in (((x + 0.62, 2.2), (x + 0.75, 3.3)), ((x + 2.56, 2.2), (x + 2.9, 3.3))):
        c.arrow(p, q, width=1.0)
        ion(c, (q[0] + 0.05, q[1] + 0.45), "Ca")
