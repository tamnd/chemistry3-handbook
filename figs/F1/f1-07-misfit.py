"""F1, Chapter 7, fig:req-misfit. The six differences for three guesses of the fast half-life, and the misfit as a band."""

from _f1_07 import B, FIELD
from _f1_07_rod import READINGS, SLOW, misfit, share

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

GUESS = (40, 56, 70)
assert [round(misfit(SLOW, h), 1) for h in GUESS] == [7.3, 1.1, 4.8]


@figure("f1-07-misfit", size=(FULL, 2.6), kind="graph",
        alt="Three panels with the differences between reading and curve at six times. For 40 minutes the first four differences are negative, down to minus 11 percent. "
            "For 56 minutes all are within 2 percent of zero. For 70 minutes the early ones are positive, up to 8 percent. A band shows the misfit: 7.3, 1.1 and 4.8 percent.")
def misfits(c):
    for i, h in enumerate(GUESS):
        x = 7.0 * i
        f = ph.Frame(c, (0, 330), (-13, 13), box=(x, 0, x + 5.4, 5.8))
        s = misfit(SLOW, h)
        c.polygon([f(0, -s), f(330, -s), f(330, s), f(0, s)], fill=tint(FIELD, 0.82), color="none", width=0)
        c.path([f(0, -13), f(0, 13)], width=0.8)
        c.segment(f(0, 0), f(330, 0), width=1.0)
        for y in (-10, 0, 10):
            c.segment(f(-6, y), f(0, y), width=0.7)
            c.label(f(-8, y), str(y), pos="left", gap=1, size="footnotesize")
        for t, y in READINGS:
            d = 100 * (y - share(t, SLOW, h))
            assert abs(d) < 13
            c.segment(f(t, 0), f(t, d), color=B, width=1.4)
            c.points([f(t, d)], color=B, r=2.6)
        c.text((x + 2.7, 6.9), f"{h} min", pos="center")
        c.text((x + 2.7, 6.2), f"misfit {s:.1f} \\%", pos="center", color=FIELD, size="small")
        c.text((x + 2.7, -0.45), "0 to 330 min", pos="center", size="small", color="muted")
    c.view(-1.0, 19.8, -0.9, 7.3)
