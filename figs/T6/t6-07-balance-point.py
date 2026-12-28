"""T6, Chapter 7, section 3. The curve E(t) as a piece of card on a finger: it balances at the mean."""

from _t6 import B, REAL, TANK, WRONG, page, says, tint, words
from _t6_07 import E_PULSE, FULL, MEAN, TIME, figure

H = 2.6


@figure("t6-07-balance-point", size=(FULL, H), kind="drawing",
        alt="The shape of E of t cut out of card, with a flat lower edge from 0 to 9 minutes. The tip of a finger holds it at 3.35 minutes, and it lies level. The highest point of the card is at 2 minutes, to the left of the finger.")
def way(c):
    page(c, FULL, H)
    x = lambda t: 1.6 + 1.0 * t  # noqa: E731
    c.path([(x(t), 2.3 + 13.0 * y) for t, y in zip(TIME, E_PULSE, strict=True)], closed=True, color=REAL, width=2.0, fill=tint(B, 0.78))
    for t in range(10):
        c.segment((x(t), 2.3), (x(t), 2.42), width=0.8)
        if t != 3:
            words(c, x(t), 2.0, str(t))
    m = x(MEAN)
    c.path([(m - 0.3, 0.2), (m - 0.3, 1.75), (m - 0.26, 2.05), (m - 0.12, 2.22), (m, 2.26), (m + 0.12, 2.22), (m + 0.26, 2.05), (m + 0.3, 1.75), (m + 0.3, 0.2)], color="#8D5A3C", width=1.6, fill="#F3D9C6")
    c.path([(m - 0.17, 2.1), (m - 0.2, 1.75), (m + 0.2, 1.75), (m + 0.17, 2.1)], color="#8D5A3C", width=0.8)
    c.segment((m, 2.3), (m, 5.9), color=TANK, width=1.4, dash="dashed")
    words(c, m + 0.1, 6.05, "mean, 3.35 minutes", pos="right", colour=TANK)
    c.segment((x(2), 5.55), (x(2), 5.9), color=WRONG, width=1.0)
    words(c, x(2), 6.15, "top, 2 minutes", colour=WRONG)
    words(c, 9.6, 1.3, "minutes", colour="mutedtext")
    says(c, 13.3, 0.35, "invented, the pulse of section 7.2")
