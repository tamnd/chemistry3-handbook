"""Q2, Chapter 2, fig:lev-two-axes. The electrons on one axis, the functions on the other, and the exact answer in the corner."""
from _q2_02 import BACK, FULL, HF, HYBRID, INK, STRUT, WAVE, card, figure, lines, page, tint


@figure("q2-02-two-axes-of-saving", size=(FULL, 3.1), kind="drawing",
        alt="A map with two arrows. To the right: more functions, 7, 24, 115, infinitely many. Upwards: how the electrons feel each other, from the mean cloud of all others to two at a time, "
            "three at a time and all at once. A box in the corner at the top on the right is the exact answer. The place at the bottom on the left is the cheapest.")
def axes(c):
    page(c, FULL, 3.1)
    x0, y0, x1, y1 = 4.0, 1.25, 12.9, 7.3
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, fill=tint("#0369A1", 0.95), layer=BACK)
    c.arrow((x0, y0), (x1 + 0.3, y0), color=INK, width=1.4)
    c.arrow((x0, y0), (x0, y1 + 0.3), color=INK, width=1.4)
    xs, ys = [4.95, 7.0, 9.05, 12.0], [1.95, 3.4, 4.85, 6.6]
    for x, w in zip(xs, ("7", "24", "115", "no end"), strict=True):
        c.segment((x, y0), (x, y1 if x < 11 else 5.95), color="light", width=0.6, layer=BACK)
        c.text((x, 0.88), STRUT + w)
    c.text(((x0 + x1) / 2, 0.35), STRUT + "functions for one water molecule", color="muted")
    for y, w in zip(ys, (("the mean cloud", "of all others"), ("two at a time",), ("three at a time",), ("all at once",)), strict=True):
        c.segment((x0, y), (x1 if y < 6 else 10.8, y), color="light", width=0.6, layer=BACK)
        lines(c, 3.8, y + 0.2 * (len(w) - 1), *w, pos="left")
    c.text((0.15, 7.75), STRUT + "how each electron feels the others", pos="right", gap=0, color="muted")
    for a0, b0, a1, b1 in ((5.05, 3.75, 8.0, 4.7), (9.1, 1.55, 11.9, 2.45)):
        c.polygon([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], color=None, fill=tint("#0369A1", 0.95), layer=BACK)
    c.point((xs[0], ys[0]), color=HF, r=3.2)
    c.text((xs[0] + 0.2, ys[0] + 0.28), STRUT + "cheapest", pos="right", gap=0, color=HF)
    c.arrow((xs[0] + 0.3, ys[0]), (xs[2], ys[0]), color=HYBRID, width=1.6)
    lines(c, xs[2] + 0.15, ys[0] + 0.21, "a finer cloth", "for the same cut", pos="right", color=HYBRID)
    c.arrow((xs[0], ys[0] + 0.55), (xs[0], ys[2]), color=WAVE, width=1.6)
    lines(c, xs[0] + 0.2, ys[2] - 0.42, "a better cut", "of the same cloth", pos="right", color=WAVE)
    card(c, 10.95, 6.05, 12.8, 7.15, color=INK, width=1.2)
    lines(c, 11.88, 6.81, "the exact", "answer")
