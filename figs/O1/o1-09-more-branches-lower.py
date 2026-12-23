"""O1, Chapter 9, fig:eli-branches-lower. The heat of hydrogenation of four alkenes C4H8 at 25 °C, from the tables of the NIST."""

from _o1_09 import CENTRE, OUT, arrow, page, put_sk, tint, words

from chb.figlib import FULL, figure

HEATS = (("but-1-ene", "one group", 125.0), ("2z-but-2-ene", "two groups, $Z$", 117.9), ("2-methylpropene", "both on one C", 116.3), ("2e-but-2-ene", "two groups, $E$", 114.8))


@figure("o1-09-more-branches-lower", size=(FULL, 2.55), kind="graph",
        alt="Four levels above one common line for butane or 2-methylpropane, the products with hydrogen. But-1-ene is highest, 125.0 kJ/mol above it, then Z-but-2-ene "
            "with 117.9, 2-methylpropene with 116.3 and E-but-2-ene with 114.8. The lower part of the axis is cut.")
def branches(c):
    page(c, FULL, 2.55)
    at = lambda h: 0.9 + (h - 105) * 0.155
    c.path([(1.4, 0.4), (1.4, 5.0)], color="ink", width=0.8, arrow="->")
    words(c, 0.15, 5.9, "heat with hydrogen, in kJ/mol", "ink", "right")
    for h in (110, 120):
        c.segment((1.3, at(h)), (1.5, at(h)), color="ink", width=0.8)
        words(c, 1.15, at(h), str(h), "mutedtext", "left")
    c.segment((1.2, 0.65), (1.6, 0.85), color="white", width=3)
    for s in (0, 0.14):
        c.segment((1.2, 0.6 + s), (1.6, 0.75 + s), color="ink", width=0.8)
    for k, (name, say, h) in enumerate(HEATS):
        x = 1.95 + 2.88 * k
        y = at(h)
        c.polygon([(x, 0.4), (x + 2.35, 0.4), (x + 2.35, y), (x, y)], fill=tint(CENTRE, 0.9), color=None)
        c.segment((x, y), (x + 2.35, y), color=CENTRE, width=2.2)
        words(c, x + 1.17, y - 0.33, "%.1f" % h)
        d, _ = put_sk(c, name, x + 0.4, y + 0.85, 0.62)
        words(c, x + 1.17, 0.75, say, "mutedtext")
