"""T3, Chapter 12, fig:gwr-gwr-build-a-claim. The 64 invented bottles before a claim that gets one part after the other. A filled dot is a bottle that fits."""

from _t3 import GREY, MASS, page, says, words
from _t3_12 import bottles, fit, fits

from chb.figlib import FULL, figure


@figure("t3-12-gwr-build-a-claim", size=(FULL, 2.7), kind="drawing",
        alt="Five fields with 64 dots each. Less plastic fits 54 bottles. With the whole bottle named it fits 48, compared with our "
            "bottle of 2020 it fits 40, by 10 percent or more it fits 24, and with a report it still fits 24.")
def views(c):
    page(c, FULL, 2.7)
    for k, lines in enumerate((["less plastic"], ["+ what:", "the whole", "bottle"], ["+ compared", "with our", "bottle of 2020"], ["+ how much:", "10 percent", "or more"], ["+ who says so:", "a report"])):
        x = 1.38 + 2.67 * k
        n = 0
        for i, b in enumerate(bottles()):
            ok = fit(b, min(k, 3), 10)
            n += ok
            p = (x - 0.91 + 0.26 * (i % 8), 5.75 - 0.26 * (i // 8))
            c.circle(p, 0.085, fill=MASS if ok else None, color=MASS if ok else GREY, width=0.6)
        assert n == fits(min(k, 3)) == (54, 48, 40, 24, 24)[k]
        words(c, x, 6.35, f"{n} of 64", colour=MASS)
        words(c, x, 3.0 - 0.2 * (len(lines) - 1), lines)
        if k:
            c.arrow((x - 1.68, 4.85), (x - 1.12, 4.85), color=GREY, width=1)
    words(c, 0.4, 1.35, "The last part throws out no bottle. It lets you ask.", pos="right", colour="mutedtext")
    says(c, 13.2, 0.5, "counted among 64 invented bottles")
