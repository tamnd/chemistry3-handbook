"""I2, Chapter 10, fig:stb-no-pure. The largest share that each ion of nickel(II) with ammonia ever has, searched over the free ammonia."""
from _i2 import STRUT, page
from _i2_10 import AMMONIA, HUE, Frame, shares

from chb.figlib import FULL, figure, tint

H = 2.5


@figure("i2-10-no-pure-three", size=(FULL, H), aspect="auto", kind="graph",
        alt="Seven bars for 0 to 6 ammonia. The bars for 1 to 5 end between 42 and 52 percent. The bars for 0 and 6 go up to 100 percent and have a "
            "dashed edge at the top.")
def pure(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 0.95, 12.9, 5.4, (-0.6, 6.6), (0, 100))
    f.axes(range(7), [0, 25, 50, 75, 100], xname="ammonia on the ion", yname="highest share in percent")
    best = [max(100 * shares(AMMONIA["Ni"], 10 ** (-5 + 0.002 * k))[n] for k in range(3500)) for n in range(1, 6)]
    assert max(best) < 52 and 41.9 < min(best) < 42.1, best
    for n, v in enumerate([100, *best, 100]):
        p, q, hue = f.x(n - 0.32), f.x(n + 0.32), HUE[n]
        c.polygon([(p, f.low), (q, f.low), (q, f.y(v)), (p, f.y(v))], fill=tint(hue, 0.75), color=None, width=0)
        c.path([(p, f.y(v)), (p, f.low), (q, f.low), (q, f.y(v))], color=hue, width=1.0)
        c.segment((p, f.y(v)), (q, f.y(v)), color=hue, width=1.2, dash="dashed" if n in (0, 6) else "solid")
        c.label(((p + q) / 2, f.y(v) - 0.32), f"{v:.0f}" if 0 < n < 6 else r"\to 100", pos="center", gap=0, color=hue)
    c.text((7.2, 4.1), STRUT + "no ion in the middle is ever alone", gap=0, color="mutedtext")
