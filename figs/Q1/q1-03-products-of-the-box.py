"""Q1, Chapter 3, fig:ope-products-of-the-box. The product of the spreads of place and momentum for the levels 1 to 10 of a box."""

from _q1_03 import INK, SQUARE, W90, WRONG, dot, frame, math, page, text, tint

from chb.figlib import figure

H = 2.35
PRODUCT = [j * math.pi * math.sqrt(1 / 12 - 1 / (2 * math.pi ** 2 * j * j)) for j in range(1, 11)]
assert [f"{p:.3f}" for p in PRODUCT] == ["0.568", "1.670", "2.627", "3.558", "4.479", "5.395", "6.309", "7.221", "8.131", "9.041"]


@figure("q1-03-products-of-the-box", size=(W90, H), kind="graph",
        alt="A graph of the product of the spreads against the number of the level, from 1 to 10. The dots climb nearly on a straight line from 0.568 to 9.041. A band under the line at 0.5 is forbidden, and the first dot lies "
            "a little over it.")
def products(c):
    page(c, W90, H)
    f = frame(c, (0, 10.6), (0, 10), (1.2, 1.2, 11.3, 5.2))
    f.axes("j", "", "", "", xticks=tuple(range(1, 11)), yticks=(0, 2, 4, 6, 8, 10), over=0.25)
    c.path([f(0, 0), f(10.6, 0), f(10.6, 0.5), f(0, 0.5)], closed=True, color=None, fill=tint(WRONG, 0.8))
    c.segment(f(0, 0.5), f(10.6, 0.5), color=WRONG, width=1.4)
    text(c, 1.35, 5.55, r"$\Delta x\,\Delta p$ in units of $\hbar$", INK, "right", gap=0)
    for j, p in enumerate(PRODUCT, 1):
        dot(c, *f(j, p), 0.09, SQUARE)
    for j, side in ((1, 0.33), (2, 0.33), (3, 0.33), (10, -0.42)):
        text(c, f(j, 0)[0], f(0, PRODUCT[j - 1])[1] + side, f"{PRODUCT[j - 1]:.3f}", SQUARE)
    text(c, f(7.6, 0)[0], f(0, 1.2)[1], r"no state lies under $\frac12$", WRONG)
    text(c, 6.2, 0.3, "level", INK)
