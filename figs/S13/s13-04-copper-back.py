"""S13, Chapter 4, fig:iso-copper-back. From the mean of copper back to the shares: how far along the road stands the flag?"""

from _s13 import page
from _s13_04 import HEAVY, ISO, LIGHT, MEAN, WALL, road

from chb.figlib import FULL, figure

LO, HI = (m for _, m, _ in ISO["Cu"])
AT = float(WALL["Cu"])
SHARE = (AT - LO) / (HI - LO)
assert (f"{AT - LO:.3f}", f"{HI - LO:.3f}", f"{100 * SHARE:.1f}") == ("0.616", "1.998", "30.8")


@figure("s13-04-copper-back", size=(FULL, 2.2), kind="graph",
        alt="A road from the light isotope of copper at 62.930 u to the heavy one at 64.928 u. A flag stands at the mean, 63.546 u. The way from the start "
            "to the flag is 0.616 u, and the whole road is 1.998 u. So the flag stands at 30.8 percent of the road.")
def back(c):
    page(c, FULL, 2.2)
    x0, x1, y = 1.4, 11.9, 2.6
    f = road(c, x0, x1, y, LO, HI, AT, (63, 65))
    c.label((f, y + 1.2), "63.546", pos="above", color=MEAN, gap=2, tick=True)
    for a, b, v, words, ink in ((x0, f, 1.55, "0.616", MEAN), (x0, x1, 0.75, "1.998", "ink")):
        c.arrow((a, v), (b, v), color=ink, width=1.0, both=True)
        c.text(((a + b) / 2, v - 0.05), words + (" u to the flag" if ink == MEAN else " u, the whole road"), pos="above", color=ink, gap=2)
    c.text((x0 + 0.45, 3.45), "start: only light", pos="right", gap=0, color=LIGHT, size="footnotesize")
    c.text((x1 - 0.45, 3.45), "end: only heavy", pos="left", gap=0, color=HEAVY, size="footnotesize")
