"""O1, Chapter 12, fig:rad-answer-shares. The four chlorides of 2-methylbutane with their shares, computed with 1, 3.8 and 5."""

from _o1_12 import KIND, RATE, page, shares, tint, words

from chb.figlib import FULL, figure

H = 2.15
FOUR = (("a", "1-chloro-2-methylbutane", 6, "primary"), ("d", "1-chloro-3-methylbutane", 3, "primary"),
        ("c", "2-chloro-3-methylbutane", 2, "secondary"), ("b", "2-chloro-2-methylbutane", 1, "tertiary"))


@figure("o1-12-answer-shares", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four bars. Place a, 1-chloro-2-methylbutane, 28 percent. Place d, 1-chloro-3-methylbutane, 14 percent. Place c, 2-chloro-3-methylbutane, "
            "35 percent. Place b, 2-chloro-2-methylbutane, 23 percent. a and d are primary, c is secondary, b is tertiary.")
def answer_shares(c):
    page(c, FULL, H)
    rate = RATE["chlorine"]
    v = shares([n for *_, n, _ in FOUR], [rate[k] for *_, k in FOUR])
    x0, k = 6.0, 0.1
    for i, ((letter, name, n, kind), s) in enumerate(zip(FOUR, v, strict=True)):
        y = 4.75 - 1.05 * i
        words(c, 0.4, y, letter, "accent")
        words(c, 0.95, y, name, pos="right")
        c.polygon([(x0, y - 0.32), (x0 + k * s, y - 0.32), (x0 + k * s, y + 0.32), (x0, y + 0.32)], fill=tint(KIND[kind], 0.6), color="ink", width=0.7)
        words(c, x0 + k * s + 0.2, y, r"%.0f \%%" % s, pos="right")
        words(c, 12.9, y, "%d %s H" % (n, kind), KIND[kind], pos="left")
    c.segment((x0, 1.1), (x0, 5.25), color="ink", width=0.9)
    words(c, x0, 0.55, "share of the product with one chlorine atom", "mutedtext", pos="right")
