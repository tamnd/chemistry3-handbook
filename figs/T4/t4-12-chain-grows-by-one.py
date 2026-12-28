"""T4, Chapter 12, Section 5. A chain grows by one or leaves, and the numbers that come from it."""

from _t4_12 import FULL, GONE, GREY, METAL, PETROL, arrow, elements, figure, page, plot, rect, says, tint, words

H = 3.5
A = 0.76


@figure("t4-12-chain-grows-by-one", size=(FULL, H), kind="graph",
        alt="Above, chains of one, two, three and four carbon atoms lie on a metal. An arrow with alpha leads from each to the next, and an arrow with one minus alpha leads up and away. Below, a bar graph of the share by number for lengths of 1 to 12 carbon atoms at alpha 0.76: 24 percent, then 18, 14, 11 and so on, each bar 0.76 times as high as the one before.")
def way(c):
    page(c, FULL, H)
    c.path([(0.2, 5.1), (13.2, 5.1), (13.2, 5.6), (0.2, 5.6)], closed=True, color=None, width=0, fill=tint(METAL, 0.4))
    words(c, 0.4, 5.35, "metal", pos="right")
    xs = (1.2, 4.2, 7.5, 11.1)
    for n, x in enumerate(xs, 1):
        for i in range(n):
            elements.atom(c, (x + 0.36 * (i - (n - 1) / 2), 5.85), "C", r=0.23, show="mark")
        up = x - 0.0
        c.path([(up, 6.25), (up, 7.35)], color=GONE, width=1.4, arrow="->")
        words(c, up + 0.12, 7.0, r"$1-\alpha$", pos="right", colour=GONE)
        if n < 4:
            y = xs[n]
            c.path([(x + 0.18 * n + 0.25, 5.9), (y - 0.18 * n - 0.5, 5.9)], color=PETROL, width=1.8, arrow="->")
            words(c, (x + y) / 2 - 0.1, 6.2, r"$\alpha$", colour=PETROL)
    words(c, 12.95, 5.9, "...", colour=PETROL)
    words(c, 13.3, 8.3, "leaves", pos="left", colour=GONE)
    at = plot(c, (1.3, 1.05, 12.6, 3.7), (0.4, 12.6), (0, 25), range(1, 13), (0, 10, 20), "carbon atoms in the chain", "percent of the chains", True)
    for n in range(1, 13):
        q = 100 * (1 - A) * A ** (n - 1)
        (x0, y0), (x1, y1) = at(n - 0.3, 0), at(n + 0.3, q)
        rect(c, x0, y0, x1, y1, colour=PETROL, fill=tint(PETROL, 0.5))
        if n < 5:
            words(c, (x0 + x1) / 2, y1 + 0.2, f"{q:.0f}", colour=PETROL, halo=True)
    says(c, 13.3, 4.35, r"computed for $\alpha = 0.76$")
