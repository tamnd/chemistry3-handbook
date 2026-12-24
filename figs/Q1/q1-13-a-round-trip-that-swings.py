"""Q1, Chapter 13, fig:scf-swing. Hydrogen at 5 bohr: the whole new cloud, or half of it."""
from _q1_13 import FULL, ONE, TWO, at_first, dens, frame, hf, page, tint, walk

from chb.figlib import figure


@figure("q1-13-a-round-trip-that-swings", size=(FULL, 2.9), kind="graph",
        alt="Number of electrons at the left atom, from 0 to 2, against the rounds done, 0 to 9. Both walks start at 1.10. The orange walk jumps up and down and farther each time: "
            "0.84, 1.24, 0.64, 1.51, 0.34, 1.79, 0.12, 1.92, 0.05. The blue walk goes to 0.97 and 1.01 and then stays at 1. Small drawings at the right show the cloud at one atom only, and at both.")
def swing(c):
    page(c, FULL, 2.9)
    v = hf.card("H2", 5.0)
    start = dens(1.0, 0.9, v["S"])
    whole = [at_first(v, p) for p in walk(v, start, 10)]
    half = [at_first(v, p) for p in walk(v, start, 10, new=0.5)]
    assert [round(x, 3) for x in whole] == [1.101, 0.844, 1.239, 0.644, 1.505, 0.336, 1.794, 0.123, 1.923, 0.054]
    assert [round(x, 3) for x in half[:5]] == [1.101, 0.972, 1.008, 0.998, 1.001]
    f = frame(c, (0, 9), (0, 2), (1.1, 1.15, 10.4, 6.45))
    f.axes("", "", xticks=range(10), yticks=(0, 0.5, 1, 1.5, 2), over=0.25)
    c.text(f(4.5, 0) - (0, 0.8), "rounds done")
    c.text((0.6, 7.0), "electrons at the left atom", pos="right", gap=0)
    for ys, colour in ((whole, TWO), (half, ONE)):
        f.curve((range(10), ys), color=colour, width=1.5)
        for i, y in enumerate(ys):
            f.point(i, y, color=colour, r=2.2)
    c.text(f(5.55, 1.9), "the whole new cloud", pos="left", color=TWO)
    c.text(f(4.93, 1.3), "half of it", color=ONE)
    # what the numbers look like
    for y, a, b in ((f(0, 1.92)[1], 0.36, 0.09), (f(0, 1)[1], 0.26, 0.26), (f(0, 0.05)[1], 0.09, 0.36)):
        for x, r in ((11.55, a), (12.75, b)):
            c.circle((x, y), r, color="muted", fill=tint("#6D28D9", 0.6), width=0.7)
            c.circle((x, y), 0.045, color=None, fill="ink")
