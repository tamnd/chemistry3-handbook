"""Q2, Chapter 12, fig:err-twice. One molecule under two names in one list."""
from _q2_12 import BAD, FULL, STRUT, figure, lines, middle, num, page, structure, tint


@figure("q2-12-twice-in-one-list", size=(FULL, 2.6), kind="drawing",
        alt="A list of six lines. Two of them, propan-2-ol and isopropanol, have different numbers, and lines lead from both to the same drawing of a molecule with three carbon atoms and an OH group on the middle one.")
def chart(c):
    page(c, FULL, 2.6)
    body = (("ethane", 7.6), ("propan-2-ol", -19.8), ("methanol", -21.4), ("hexane", 10.2), ("isopropanol", -18.6), ("benzene", -3.6))
    for i, (n, v) in enumerate(body):
        y = 6.0 - i
        if "propan" in n:
            c.polygon([(0.1, y - 0.42), (6.1, y - 0.42), (6.1, y + 0.42), (0.1, y + 0.42)], color=None, fill=tint(BAD, 0.85))
            c.arrow((6.2, y), (8.3, 3.6 + 0.35 * (1 if i < 3 else -1)), color=BAD, width=1.4)
        c.text((0.3, y), STRUT + n, pos="right", gap=0)
        c.text((5.9, y), STRUT + num(v, 1), pos="left", gap=0)
        c.segment((0.1, y - 0.5), (6.1, y - 0.5), color="light", width=0.6)
    middle(c, structure("structures/propan-2-ol.yaml"), 20, 15, 0.8, (10.8, 3.7))
    lines(c, 10.8, 0.95, "one structure, two values", color=BAD)
    lines(c, 10.8, 0.4, "(invented numbers)", color="muted", size="footnotesize")
