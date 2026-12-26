"""T1, Chapter 5, Section 2. In which round a molecule reacts: a thousand of them, with a chance of one in five."""

from _t1 import page, tint, words
from _t1_05 import LINE, NH3, plot

from chb.figlib import FULL, figure

H = 2.7
bars = [1000 * 0.2 * 0.8 ** (n - 1) for n in range(1, 21)]
assert [round(b, 1) for b in bars[:4]] == [200, 160, 128, 102.4] and round(bars[14], 1) == 8.8
mean = sum(n * b for n, b in enumerate([1000 * 0.2 * 0.8 ** k for k in range(400)], 1)) / 1000
assert abs(mean - 5) < 1e-9


@figure("t1-05-thousand-molecules", size=(FULL, H), kind="graph",
        alt="Twenty bars that get shorter. In round 1 react 200 of a thousand molecules, in round 2 160, in round 3 128, in round 4 102, and so on. In round 15 it is about 9. An arrow under the axis marks the mean at 5 rounds.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.25, 12.9, 5.7), (0, 20.8), (0, 212), [n for n in range(1, 21) if n != 5], (0, 50, 100, 150, 200), "", "molecules that react in this round", grid=True)
    for n, b in enumerate(bars, 1):
        x, y0 = at(n, 0)
        y1 = at(n, b)[1]
        c.path([(x - 0.2, y0), (x + 0.2, y0), (x + 0.2, y1), (x - 0.2, y1)], closed=True, width=0.8, fill=tint(NH3, 0.45))
    for n in (1, 2, 3, 15):
        words(c, at(n, 0)[0], at(0, bars[n - 1])[1] + 0.25, f"{bars[n - 1]:.0f}")
    x = at(5, 0)[0]
    words(c, x, 0.93, "5", colour=LINE)
    c.arrow((x, 0.3), (x, 0.7), color=LINE, width=1.6)
    words(c, x + 0.15, 0.4, "the mean", pos="right", colour=LINE)
    words(c, 9.6, 0.4, "round", colour="mutedtext")
