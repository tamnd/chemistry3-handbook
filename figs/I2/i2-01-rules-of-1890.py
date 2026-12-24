"""I2, Chapter 1, fig:wer-rules. The rule of the hands on the parts of the yellow salt: seven finished molecules."""

import math

from _i2_01 import ball, bond, metal, page, panel

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-01-rules-of-1890", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Left, one cobalt atom with three lines to three chlorine atoms. Right, six molecules of ammonia, each a nitrogen with three "
            "lines to three hydrogen atoms. Under the cobalt chloride: three hands, all taken. Under the ammonia: three hands, all taken, six "
            "times. Nothing joins the two sides.")
def rules_of_1890(c):
    page(c, FULL, 2.3)
    panel(c, 0.1, 0.1, 4.3, 5.75)
    panel(c, 4.6, 0.1, 13.36, 5.75)

    def star(p, middle, end, hue, arm, r, way=90):
        for k in range(3):
            a = math.radians(way + 120 * k)
            q = (p[0] + arm * math.cos(a), p[1] + arm * math.sin(a))
            bond(c, p, q, r, r if end == "Cl" else 0.24)
            ball(c, q, end, hue, r if end == "Cl" else 0.24)
        if middle == "Co":
            metal(c, p, "Co", r)
        else:
            ball(c, p, middle, "#2563EB", r)
    star((2.2, 3.15), "Co", "Cl", "#15803D", 1.25, 0.36)
    for i in range(6):
        star((6.1 + 2.88 * (i % 3), 4.35 - 1.85 * (i // 3)), "N", "H", "#64748B", 0.8, 0.29)
    c.text((2.2, 1.15), r"\strut one cobalt chloride", gap=0)
    c.text((2.2, 0.6), r"\strut three hands, all taken", gap=0, color="muted")
    c.text((8.98, 1.15), r"\strut six ammonia", gap=0)
    c.text((8.98, 0.6), r"\strut three hands each, all taken", gap=0, color="muted")
