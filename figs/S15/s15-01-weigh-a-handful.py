"""S15, Chapter 1, fig:gra-weigh-a-handful. 1, 10 and 100 grains on a scale with steps of 0.1 g, and the number of grains in 1 kg that follows.

The still picture of interactive/weigh-a-handful.
"""

from _s15 import MARK, page, pocket_scale
from _s15_01 import RICE, heap

from chb.figlib import FULL, figure, tint

STEP = 0.1


def band(n):
    """The display in g and the smallest and the largest number of grains in 1000 g that fit to it, for grains of 0.020 g."""
    shows = round(0.020 * n, 1)
    low = 1000 * n / (shows + STEP / 2)
    return shows, low, 1000 * n / (shows - STEP / 2) if shows > STEP / 2 else None


assert band(1)[0] == 0 and band(1)[2] is None and round(band(1)[1]) == 20_000
assert [round(v) for v in band(10)[1:]] == [40_000, 66_667] and [round(v) for v in band(100)[1:]] == [48_780, 51_282]


@figure("s15-01-weigh-a-handful", size=(FULL, 2.9), kind="graph",
        alt="Three rows. One grain: the scale shows 0.0 g, and the bag can have any number above 20,000. Ten grains: 0.2 g, and the bar goes from 40,000 to "
            "66,700. A hundred grains: 2.0 g, and the bar is short, from 48,800 to 51,300.")
def rows(c):
    page(c, FULL, 2.9)
    x0, unit = 5.2, 0.9                            # cm for 10,000 grains
    for t in range(0, 9, 2):
        x = x0 + unit * t
        c.segment((x, 0.75), (x, 6.5), color="light", width=0.6)
        c.text((x, 0.5), f"{t * 10000:,}", size="footnotesize")
    c.text((x0 + 4 * unit, 0.08), "grains in 1 kg", size="footnotesize", color="mutedtext")
    names = []
    for k, n in enumerate((1, 10, 100)):
        y = 4.7 - 1.95 * k
        shows, low, high = band(n)
        top = pocket_scale(c, 2.9, y, f"{shows:.1f} g", 2.5)
        heap(c, 2.9, top, n, 0.3 if n == 1 else 1.0 if n == 10 else 2.0, seed=3, high=0.1 if n == 1 else 0.2 if n == 10 else 0.6)
        c.text((0.85, y + 0.5), f"{n}")
        a, b = x0 + unit * low / 1e4, x0 + unit * (high / 1e4 if high else 8.5)
        c.path([(a, y + 0.3), (b, y + 0.3), (b, y + 0.9), (a, y + 0.9)], closed=True, color=None if high is None else MARK, width=0.8, fill=tint(MARK, 0.72))
        if high is None:
            c.arrow((b - 0.2, y + 0.6), (b + 0.4, y + 0.6), color=MARK, width=1.1)
            names.append((x0 + unit * 5, y + 1.17, "any number above 20,000"))
        else:
            names.append(((a + b) / 2, y + 1.17, f"{round(low, -2):,.0f} to {round(high, -2):,.0f}"))
    c.text((0.85, 6.5), "grains", size="footnotesize", color="mutedtext")
    c.segment((x0 + 5 * unit, 0.75), (x0 + 5 * unit, 6.0), color=RICE, width=1.0, dash="dashed")
    for x, y, words in names:
        c.path([(x - 0.115 * len(words), y - 0.2), (x + 0.115 * len(words), y - 0.2), (x + 0.115 * len(words), y + 0.24), (x - 0.115 * len(words), y + 0.24)], closed=True, color=None, fill="white")
        c.text((x, y), words, color=MARK)
