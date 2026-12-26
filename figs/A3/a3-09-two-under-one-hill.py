"""A3, Chapter 9, fig:clm-two-under. Two substances under one smooth hill."""

from _a3_09 import FIRST, SECOND, hills, lines, model, np, page, peak, plot, words
from chb.figlib import FULL, figure

H = 2.8


@figure("a3-09-two-under-one-hill", size=(FULL, H), kind="graph",
        alt="A thick line rises from the base, has one top and comes down again. Under it stand two hills, a blue one with its top at 5.00 minutes "
            "and an ochre one of half the height at 5.16 minutes. The thick line has no second top and no shoulder.")
def draw(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.35, 9.2, 6.4), (4.5, 5.7), (0, 1.25), (4.6, 4.8, 5.0, 5.2, 5.4, 5.6), x="minutes")
    s, d = 0.1, 0.16
    parts = [(5.0, s, 1, 0, FIRST), (5.0 + d, s, 0.5, 0, SECOND)]
    hills(c, f, (4.5, 5.7), parts, width=2.4)
    t = np.linspace(4.5, 5.7, 250)
    c.path(f.pts(t, peak(t, 5.0, s)), color=FIRST, width=1.0)
    c.path(f.pts(t, peak(t, 5.0 + d, s, 0.5)), color=SECOND, width=1.0, dash="densely dashed")
    lines(c, 9.6, 5.4, ["the thick line:", "all that one sees"], pos="right")
    lines(c, 9.6, 3.9, ["two substances,", "one top"], "mutedtext", "right")
    words(c, 9.6, 2.5, r"$R_\mathrm{s} = 0.40$", pos="right")
    model(c, 13.0, 6.75)
