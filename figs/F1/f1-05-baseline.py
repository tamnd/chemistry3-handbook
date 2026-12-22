"""F1, Chapter 5, fig:are-baseline. One peak on a line that climbs, and three lines that somebody can draw under it."""

from _f1_05 import A_PEAK, AREA, CURVE, GAP, peak, peak_area

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def under(t):
    """The signal of the detector without any substance, in mV."""
    return 10 + 0.2 * t


@figure("f1-05-baseline", size=(FULL, 2.5), kind="graph",
        alt="The same peak three times, on a signal that climbs from 10 to 14 millivolts. Left: the area down to zero is 741 millivolt "
            "seconds. Middle: the area down to a level line at 10 millivolts is 541. Right: the area down to the line that joins "
            "the two feet of the peak is 501, and only this one is the area of the substance.")
def baseline(c):
    h, s = A_PEAK
    ts = [0.1 * i for i in range(201)]
    for i, (name, low, size) in enumerate((("down to zero", lambda t: 0.0, 741), ("down to the start", lambda t: 10.0, 541),
                                           ("from foot to foot", under, 501))):
        area = sum(peak(t, h, s, 10) + under(t) - low(t) for t in ts[:-1]) * 0.1 + 0.05 * (under(20) - low(20) - under(0) + low(0))
        assert round(area) == size
        g = ph.Frame(c, (0, 20), (0, 125), box=(5.4 * i, 0, 5.4 * i + 4.6, 4.8))
        top = [g(t, peak(t, h, s, 10) + under(t)) for t in ts]
        c.polygon([*top, *(g(t, low(t)) for t in reversed(ts))], fill=tint(GAP, 0.6), color="none", width=0)
        c.polygon([*top, *(g(t, under(t)) for t in reversed(ts))], fill=tint(AREA, 0.65), color="none", width=0)
        g.axes("", "", "", "", xticks=(0, 10, 20), yticks=(0, 50, 100), yticklabels=("0", "50", "100") if i == 0 else ("", "", ""),
               over=0.2)
        c.path([g(0, low(0)), g(20, low(20))], color=GAP if i < 2 else AREA, width=1.3)
        c.curve(top, color=CURVE, width=1.6)
        c.text(g(13.4, 82), f"{size}", pos="right", color=GAP if i < 2 else AREA, gap=0)
        c.text((5.4 * i + 2.4, 5.5), name, pos="center")
    assert round(peak_area(h, s)) == 501
    c.text((15.4, -1.25), "time (s)", pos="left", gap=0)
