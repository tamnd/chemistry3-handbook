"""A2, Chapter 5, fig:ifr-silent-triple. The triple zone of two measured curves at one scale, each divided by the light beside the valley."""

from _a2_05 import FULL, INK, WIDTH, Curve, np, page, record, text

from chb.figlib import figure

H = 3.1
SCALE = (0.977, 1.012)


def beside(name):
    """The curve divided by the light on both sides of the zone from 2203 to 2219, and the share that the valley takes."""
    x, y = record(name)
    side = np.mean([y[(x > 2190) & (x < 2203)].mean(), y[(x > 2219) & (x < 2232)].mean()])
    return (x, y / side), 1 - y[(x > 2203) & (x < 2219)].min() / side


ONE, TWO = beside("alkyne-one-end-584324"), beside("alkyne-same-ends-584539")
assert 0.017 < TWO[1] < ONE[1] < 0.019


@figure("a2-05-silent-triple", size=(FULL, H), kind="spectrum",
        alt="Two wavy curves from 2400 to 2000, stretched very much. Each has a small narrow valley near 2210, a little less than two bars deep, where a bar is one part in a hundred of the light.")
def triple(c):
    page(c, FULL, H)
    for (y0, y1), (data, _), words, bar, kw in (((4.65, 7.7), ONE, "one triple bond", 0.98, {}),
                                           ((1.2, 4.25), TWO, "two triple bonds", 0.998, {"ticks": (2400, 2300, 2200, 2100, 2000), "axis": "wavenumber in cm$^{-1}$"})):
        s = Curve(c, (0.3, WIDTH - 0.3, y0, y1), data, 2400, 2000, scale=SCALE, **kw)
        text(c, s.x(2045), s.light(0.982), words, size="small")
        a, b, x = s.light(bar), s.light(bar + 0.01), s.x(2380)
        c.segment((x, a), (x, b), color=INK, width=1.4)
        for y in (a, b):
            c.segment((x - 0.08, y), (x + 0.08, y), color=INK, width=1.4)
        text(c, x + 0.15, (a + b) / 2, "1 \\% of the light", pos="right")
