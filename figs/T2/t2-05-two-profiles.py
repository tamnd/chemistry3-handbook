"""T2, Chapter 5, fig:cnv-two-profiles. The speed across a pipe in smooth and in turbulent flow with the same mean speed."""

from _t2 import MOMENTUM, STILL, WATER, hatch, says, words
from _t2_05 import BACK, FILL, page, rect, wild

from chb.figlib import FULL, figure


@figure("t2-05-two-profiles", size=(FULL, 2.75), kind="graph",
        alt="Two pipes from the side with arrows for the speed. In the smooth flow the tips of the arrows lie on a parabola that reaches "
            "twice the mean speed. In the turbulent flow they lie on a flat front that falls steeply only at the walls.")
def views(c):
    page(c, FULL, 2.75)
    flat = wild()
    top = flat[-1][1]
    assert round(top, 1) == 1.2
    lo, hi, unit = 1.45, 5.35, 2.05                                                                 # unit: cm for the mean speed
    mid, half = (lo + hi) / 2, (hi - lo) / 2
    speeds = (("smooth", lambda r: 2 * (1 - r * r), "the middle: 2 times the mean"),
              ("turbulent", lambda r: next(v for s, v in flat if s <= r + 1e-9), "the middle: 1.2 times the mean"))
    for i, (name, f, note) in enumerate(speeds):
        x = 1.1 + 6.5 * i
        rect(c, x - 0.4, lo, x + 5.2, hi, colour=None, fill=WATER, k=0.9, width=0, layer=BACK)
        hatch(c, x - 0.4, hi, x + 5.2, hi + 0.25)
        hatch(c, x - 0.4, lo - 0.25, x + 5.2, lo)
        c.segment((x, lo), (x, hi), color="ink", width=0.7)
        for k in range(-6, 7):
            r = abs(k) / 6.5
            v = f(r)
            c.arrow((x, mid + half * k / 6.5), (x + unit * v, mid + half * k / 6.5), color=WATER, width=1.0)
        side = [(x + unit * f(r), mid + half * r) for r in [k / 200 for k in range(200)]] + [(x, hi)]
        c.path([(a, 2 * mid - b) for a, b in reversed(side)] + side[1:], color=MOMENTUM, width=2.0)
        c.segment((x + unit, lo), (x + unit, hi), color=STILL, width=0.9, dash="dashed", layer=FILL)
        words(c, x + 2.4, 6.35, f"{name} flow")
        words(c, x + 2.4, 0.75, note)
    words(c, 1.1 + unit + 0.1, 0.25, "dashed: the mean speed", colour=STILL)
    says(c, 13.0, 0.25, "computed")
