"""P3, Chapter 10, fig:mix-fish-in-warm-water. The most oxygen that fresh water holds under air, from winter to summer."""

from _p3 import page
from _p3_10 import WATER, lines, oxygen, pl, tint

from chb.figlib import FULL, figure

H = 2.6


@figure("p3-10-fish-in-warm-water", size=(FULL, H), kind="graph",
        alt="Milligrams of oxygen in a litre of fresh water under air against the temperature, from 0 to 35 degrees Celsius. The "
            "curve falls from 14.6 to 7.0. A winter river at 5 degrees can hold 12.8 and a summer river at 25 degrees 8.3.")
def fish(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 35), (0, 15), box=(1.2, 0.9, 10.6, 5.8))
    c.path([f(0, 0), *f.fn(oxygen), f(35, 0)], color=None, closed=True, fill=tint(WATER, 0.88))
    f.axes(r"\theta", "", "°C", "", xticks=range(0, 36, 5), yticks=(0, 5, 10, 15))
    c.text((1.4, 6.25), "oxygen, mg/L", pos="right")
    f.curve(oxygen, color=WATER)
    for t, words in ((5, "winter river"), (25, "summer river")):
        y = oxygen(t)
        c.segment(f(t, 0), f(t, y), color=WATER, width=0.7, dash="dashed")
        c.points([f(t, y)], r=2.4, color=WATER)
        c.text(f(t, y) + (0.08, 0.12), f"{y:.1f}", pos="above right")
        lines(c, f(t, 3.2) + (0.1, 0), (words, f"{t} °C"), "right")
