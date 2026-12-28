"""T3, Chapter 11, fig:fpr-price. Shares by money at a half, one and two times the price of chlorine."""

from _t3 import MASS, page, says, words
from _t3_11 import PAPER, bar, money_share

from chb.figlib import figure

INK = {"chlorine": MASS, "sodium hydroxide": PAPER, "hydrogen": "#6D28D9"}


@figure("t3-11-price-moves-the-share", size=(5.3, 2.7), kind="graph", aspect="auto",
        alt="Three bars of the same length with the shares by money. Chlorine at half the price: chlorine 22 percent, sodium hydroxide 66, hydrogen 12. At the mean price: 36, 54 and 10. At twice the price: 52, 40 and 7.")
def fig(c):
    page(c, 5.3, 2.7)
    x0, long = 4.0, 9.1
    seen = []
    for i, (times, t) in enumerate(((0.5, "half the price"), (1, "the mean price"), (2, "twice the price"))):
        y, x = 4.2 - 1.3 * i, x0
        words(c, x0 - 0.2, y + 0.4, t, pos="left")
        for name, s in money_share(times).items():
            bar(c, x, y, s * long, 0.8, INK[name], hatch=name == "sodium hydroxide", k=0.65)
            m = x + s * long / 2
            if name == "sodium hydroxide":
                c.polygon([(m - 0.45, y + 0.15), (m + 0.45, y + 0.15), (m + 0.45, y + 0.65), (m - 0.45, y + 0.65)], fill="white", color="white", width=0.1)
            words(c, m, y + 0.4, f"{100 * s:.0f}\\%", size="footnotesize" if s < 0.09 else None) if s < 0.09 else words(c, m, y + 0.4, f"{100 * s:.0f}\\%")
            seen.append(round(100 * s))
            x += s * long
    assert seen == [22, 66, 12, 36, 54, 10, 52, 40, 7]
    for x, name in ((2.6, "chlorine"), (5.6, "sodium hydroxide"), (10.2, "hydrogen")):
        bar(c, x, 5.8, 0.55, 0.4, INK[name], hatch=name == "sodium hydroxide", k=0.65)
        words(c, x + 0.7, 6.0, name, pos="right")
    says(c, 13.2, 0.5, "computed from mean prices of 2010 to 2020")
