"""F5, Chapter 7, Section 1: the fast way, as a picture of halves and as a count of products."""

from _f5_07 import CHOSEN, FULL, INK, RAW, Plot, figure, np, page, tint, words

ORDER = ([[0, 1, 2, 3, 4, 5, 6, 7]], [[0, 2, 4, 6], [1, 3, 5, 7]], [[0, 4], [2, 6], [1, 5], [3, 7]], [[0], [4], [2], [6], [1], [5], [3], [7]])


@figure("f5-07-fast-by-halves", size=(FULL, 2.25), kind="drawing",
        alt="Four rows of eight cells. One group with the places 0 to 7. Two groups, 0 2 4 6 and 1 3 5 7. Four groups, 0 4, 2 6, 1 5 and 3 7. Eight single cells. Between the rows, three times, an arrow up with the words 8 products.")
def halves(c):
    page(c, FULL, 2.25)
    side = 0.62
    for r, groups in enumerate(ORDER):
        gap = (0, 0.5, 0.5, 0.5)[r]
        wide = 8 * side + gap * (len(groups) - 1)
        x, y = 5.1 - wide / 2, 4.8 - 1.5 * r
        for g in groups:
            for k, n in enumerate(g):
                odd = n % 2
                c.polygon([(x + k * side, y), (x + (k + 1) * side, y), (x + (k + 1) * side, y + 0.62), (x + k * side, y + 0.62)], fill=tint(CHOSEN, 0.8) if odd else "white", color=RAW, width=0.7)
                words(c, x + (k + 0.5) * side, y + 0.31, str(n))
            x += len(g) * side + gap
    for r in range(3):
        y = 4.8 - 1.5 * r
        c.arrow((10.1, y - 0.75), (10.1, y - 0.12), color=CHOSEN, width=1.5)
        words(c, 10.4, y - 0.43, "join: 8 products", CHOSEN, pos="right")
    for r, text in enumerate(("one time eight", "two times four", "four times two", "eight single")):
        words(c, 10.4, 5.11 - 1.5 * r, text, pos="right")


@figure("f5-07-work-against-size", size=(4.55, 2.4), kind="graph",
        alt="Products against readings, both scales in powers of ten. The plain way climbs from 64 at 8 readings to a million millions at a million readings. The fast way climbs from 24 to 20 million.")
def work(c):
    page(c, 4.55, 2.4)
    p = Plot(c, (1.35, 1.2, 9.0, 5.45), (0.5, 6.3), (0, 12.8))
    p.curve(lambda x: 2 * x, 0.9, 6, color=RAW, width=1.6)
    p.curve(lambda x: x + np.log10(x / np.log10(2)), 0.9, 6, color=CHOSEN, width=1.6)
    for n in (8, 1024, 2 ** 20):
        x = np.log10(n)
        if x < 6.03:
            p.dots([min(x, 6)], [2 * min(x, 6)], r=2.6, color=RAW)
            p.dots([min(x, 6)], [min(x, 6) + np.log10(np.log2(n))], r=2.6, color=CHOSEN)
    power = lambda v: f"$10^{{{int(v)}}}$"
    p.axes((1, 2, 3, 4, 5, 6), (0, 3, 6, 9, 12), "readings", "products", fx=power, fy=power)
    words(c, 9.15, p.at(6, 12)[1], "plain way", RAW, pos="right")
    words(c, 9.15, p.at(6, 7.3)[1], "fast way", CHOSEN, pos="right")
    p.text(2.2, 7.6, "1024 readings", INK)
    p.upright(np.log10(1024), 0, 6.9, color=RAW, width=0.6)
    assert round(1e6 * np.log2(1e6) / 1e6) == 20
