"""F2, Chapter 13, fig:was-dates. Two bottles of ether: one with its dates, one without."""

from _f2_01 import HOT
from _f2_13 import GOOD, STEEL, words
from _f2_ghs import pictogram

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-13-two-dates", size=(0.9 * FULL, 2.55), kind="drawing",
        alt="Two brown bottles of diethyl ether with the flame pictogram. The left label says: received 2 February 2026, opened 10 March 2026, goes by 10 September "
            "2026. On the right label the three lines for the dates are empty.")
def dates(c):
    c.view(0, 12.06, 0, 5.57)
    for x, tone, lines, below in ((3.05, GOOD, ("2 February 2026", "10 March 2026", "10 September 2026"), "each reader can count the days"), (9.05, HOT, ("", "", ""), "nobody knows how old it is")):
        w, h, y = 5.4, 4.7, 0.65
        c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.76 * h), (x + 0.6, y + 0.9 * h), (x + 0.6, y + 0.94 * h), (x - 0.6, y + 0.94 * h), (x - 0.6, y + 0.9 * h), (x - w / 2, y + 0.76 * h)],
               closed=True, fill="#F3E3CF", width=1.2)
        c.rounded_rect(x - 0.75, y + 0.92 * h, x + 0.75, y + 1.03 * h, 0.05, fill=STEEL, color=None)
        c.rounded_rect(x - 2.55, 0.8, x + 2.55, 4.15, 0.05, fill="white", width=0.9)
        words(c, x - 2.35, 3.8, r"\textbf{diethyl ether}", pos="right", size="small")
        words(c, x - 2.35, 3.25, "peroxide former", pos="right")
        pictogram(c, x + 1.95, 3.45, 0.52, "GHS02")
        for i, (name, value) in enumerate(zip(("received", "opened", "goes by"), lines, strict=True)):
            v = 2.35 - 0.52 * i
            words(c, x - 2.35, v, name, pos="right")
            c.segment((x - 0.7, v - 0.17), (x + 2.35, v - 0.17), width=0.5, color="muted")
            words(c, x - 0.6, v, value, pos="right", color=GOOD)
        words(c, x, 0.3, below, color=tone)
