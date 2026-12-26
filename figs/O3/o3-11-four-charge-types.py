"""O3, Chapter 11, fig:ipr-four-charge-types. Start and pass of four kinds of steps, and what more ionising power does to the rate."""

from _o3_11 import LEFT_OVER, OUT, STRUT, ion, page, stretched, words
from chb.figlib import FULL, figure


@figure("o3-11-four-charge-types", size=(FULL, 3.1), kind="drawing",
        alt="Four rows. A whole molecule opens: a long arrow upwards. An amine and a halide without charges get two charged ends: a long arrow upwards. A hydroxide ion meets a neutral halide and the minus spreads: a short arrow downwards. A hydroxide ion meets a cation and the charges shrink: a long arrow downwards.")
def views(c):
    page(c, FULL, 3.1)
    for x, t in ((2.0, "the kind of step"), (5.55, "start"), (9.1, "pass"), (12.0, "the rate")):
        c.text((x, 7.45), STRUT + t, color="mutedtext")
    rows = ((("a bond opens:", "charge appears"), (("RCl", 0),), (("R", r"\delta+"), ("Cl", r"\delta-")), 1.0, "much faster"),
            (("two neutral ones meet:", "charge appears"), (("R_3N", 0), ("RX", 0)), (("N", r"\delta+"), ("X", r"\delta-")), 1.0, "much faster"),
            (("an ion and a neutral one:", "charge spreads"), (("HO^{-}", -1), ("RX", 0)), (("HO", r"\delta-"), ("X", r"\delta-")), -0.42, "a little slower"),
            (("plus and minus meet:", "charge goes"), (("HO^{-}", -1), ("R^{+}", 1)), (("HO", r"\delta-"), ("R", r"\delta+")), -1.0, "much slower"))
    for k, (name, start, top, long, says) in enumerate(rows):
        y = 6.15 - 1.75 * k
        c.segment((0.2, y + 0.95), (13.26, y + 0.95), color="muted", width=0.6)
        words(c, 0.2, y + 0.24, name[0])
        words(c, 0.2, y - 0.24, name[1])
        for i, (t, sign) in enumerate(start):
            ion(c, 5.55 + (1.3 * i - 0.65 if len(start) == 2 else 0), y, t, sign, 0.45)
        c.arrow((6.8, y), (7.5, y), color="ink", width=1.0)
        middle = k in (1, 2)
        stretched(c, 9.1, y - 0.1, 1.05 if middle else 0.8, 0.4, top[0][0], top[1][0], (top[0][1], top[1][1]))
        if middle:
            ion(c, 9.1, y - 0.1, "R", 0, 0.33)
        ink = LEFT_OVER if long > 0 else OUT
        c.arrow((10.8, y - 0.6 * long), (10.8, y + 0.6 * long), color=ink, width=2.2)
        words(c, 11.03, y, says, ink)
