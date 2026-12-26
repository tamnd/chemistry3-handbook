"""I2, Chapter 10, fig:stb-check-curves, for @chk:stb-read-curves. The shares of cobalt(II) with ammonia (Bjerrum 1945). The metal has no name
on the picture, and its caption gives none."""
from _i2 import page
from _i2_10 import AMMONIA, HUE, Frame, shares, ten

from chb.figlib import FULL, figure

H = 2.9
TOP = {0: (-3.55, 90), 1: (-2.05, 51), 2: (-1.38, 47), 3: (-0.86, 47), 4: (-0.27, 52), 5: (0.5, 55), 6: (1.4, 80)}


@figure("i2-10-check-read-the-curves", size=(FULL, H), aspect="auto", kind="graph",
        alt="Seven curves for the ions with 0 to 6 ammonia, over a lower axis from 10 to the power of minus 4 to 100, with a grid. A dashed line "
            "stands at 0.1 mol/L.")
def unknown(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 1.0, 13.0, 6.5, (-4, 2), (0, 100))
    marks = [a + k for a in range(-4, 2) for k in (0, 0.30103, 0.69897)] + [2]
    for v in marks:
        c.segment((f.x(v), f.low), (f.x(v), f.high), color="light", width=0.5)
    f.axes(range(-4, 3), [0, 20, 40, 60, 80, 100], xname="free ammonia in mol/L", yname="share in percent", xl=[ten(k) if k < 1 else str(10 ** k) for k in range(-4, 3)])
    here = [round(100 * v, 1) for v in shares(AMMONIA["Co"], 0.1)]
    assert here == [0.6, 7.5, 32.0, 36.0, 20.7, 3.1, 0.1], here
    c.segment((f.x(-1), f.low), (f.x(-1), f.high), color="#B45309", width=1.6, dash="dashed")
    for n in range(7):
        f.curve(lambda x, n=n: 100 * shares(AMMONIA["Co"], 10 ** x)[n], color=HUE[n], width=1.8)
        c.label(f.at(*TOP[n]), rf"\mathbf{{{n}}}", pos="center", gap=0, color=HUE[n], halo=True)
