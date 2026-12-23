"""A2, Chapter 5, fig:ifr-problem-old-oil. A cooking oil before and after a summer in air and light. Both curves are invented."""

from _a2_05 import FULL, WIDTH, Curve, invented, page, text

from chb.figlib import figure

H = 3.2
BOTH = ((2925, .8, 40), (2854, .65, 28), (1745, .88, 24), (1463, .4, 24), (1377, .22, 18), (1238, .3, 40), (1160, .7, 40), (1098, .35, 30), (722, .35, 20))
SPRING = (*BOTH, (3008, .32, 20), (1654, .1, 18))
SUMMER = (*BOTH, (3008, .12, 20), (3430, .2, 300), (1718, .42, 34), (970, .22, 20))


@figure("a2-05-problem-old-oil", size=(FULL, H), kind="spectrum",
        alt="Two curves. In spring there are valleys at 3008, 2925, 2854 and 1745, and the left end is flat. After the summer a wide shallow valley stands near 3430, the valley at 3008 is smaller, and the deep one at 1745 has a shoulder at its right side.")
def oil(c):
    page(c, FULL, H)
    for k, (words, bands) in enumerate((("in spring", SPRING), ("after the summer", SUMMER))):
        y = 4.75 - 3.5 * k
        last = {"ticks": (4000, 3500, 3000, 2500, 2000, 1500, 1000), "axis": "wavenumber in cm$^{-1}$"} if k else {}
        s = Curve(c, (0.3, WIDTH - 0.3, y, y + 3.25), invented(bands, 4000, 600), 4000, 600, scale=(0.08, 1.0), **last)
        text(c, s.x(2300), y + 1.0, words, size="small")
        text(c, s.at(1745)[0] - 0.12, s.light(0.2), "1745", pos="left", gap=0)
        if not k:
            for v in (3008,):
                text(c, s.at(v)[0] - 0.12, s.at(v)[1] - 0.05, str(v), pos="left", gap=0)
            text(c, s.x(2925) - 0.15, s.light(0.25), "2925", pos="left", gap=0)
            text(c, s.x(2854) + 0.15, s.light(0.35), "2854", pos="right", gap=0)
