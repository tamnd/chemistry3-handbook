"""O1, Chapter 7, fig:hil-problem-ratio. The shares of two products at 0 and at 100 °C, invented."""

from _o1_07 import HIGH, LOW, page, tint

from chb.figlib import WIDE, figure

SHARES = (("0 °C", 96, 4), ("100 °C", 88, 12))


@figure("o1-07-problem-ratio-changes", size=(WIDE, 1.6), kind="graph",
        alt="Two bars, each cut into two parts. At 0 degrees 96 percent of product B and 4 percent of product C, at 100 degrees 88 and 12 percent.")
def shares(c):
    page(c, WIDE, 1.6)
    for n, (t, b, d) in enumerate(SHARES):
        y, x0, k = 2.05 - 1.35 * n, 1.7, 0.088
        assert b + d == 100
        for a, w, ink in ((0, b, LOW), (b, d, HIGH)):
            c.polygon([(x0 + k * a, y), (x0 + k * (a + w), y), (x0 + k * (a + w), y + 0.8), (x0 + k * a, y + 0.8)], color=ink, width=0.8, fill=tint(ink, 0.65))
            if w > 10:
                c.text((x0 + k * (a + w / 2), y + 0.4), f"{w} \\%", pos="center")
            else:
                c.text((x0 + k * (a + w / 2), y + 0.8), f"{w} \\%", pos="above", gap=2)
        c.text((x0 - 0.15, y + 0.4), t, pos="left", gap=0)
    c.text((x0 + 44 * k, 3.4), "B", pos="center", color=LOW)
    c.text((x0 + 91 * k, 3.4), "C", pos="center", color=HIGH)
    c.text((1.7, 0.25), "shares of the products", pos="right", gap=0, color="mutedtext")
