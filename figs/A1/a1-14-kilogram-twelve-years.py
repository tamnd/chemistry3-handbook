"""A1, Chapter 14, fig:qua-kilogram. The 217 values of the check on the kilogram with the limits of the years up to 1984."""

from _a1_14 import ANALYTE, GREY, LIMIT, kilogram, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS, S = kilogram()
OUT = [(t, v) for t, v in ROWS if t > 1985 and abs(v) > 3 * S]
assert [round(t, 2) for t, _ in OUT] == [1986.51, 1987.02]


@figure("a1-14-kilogram-twelve-years", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="217 points from November 1975 to June 1988, between minus 0.12 and plus 0.15 mg. The limits lie at 0.092 mg on both sides. Before 1985 the points lie around zero. After it most lie above zero, but only two "
            "are above the upper limit, one in 1986 and one in 1987.")
def years(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (1975.5, 1988.8), (-0.13, 0.16), box=(1.5, 1.05, 12.95, 5.85))
    p, q = f(1975.5, -0.13), f(1985, 0.16)
    c.polygon([tuple(p), (q[0], p[1]), tuple(q), (p[0], q[1])], fill=tint(GREY, 0.93), color=None)
    f.axes("", "", "", "", xticks=(1976, 1978, 1980, 1982, 1984, 1986, 1988), yticks=(-0.10, -0.05, 0, 0.05, 0.10, 0.15), yticklabels=("$-0.10$", "$-0.05$", "0", "0.05", "0.10", "0.15"),
           grid=False, over=0.1)
    for k in (-3, 0, 3):
        c.segment(f(1975.5, k * S), f(1988.8, k * S), color=LIMIT if k else "ink", width=1.2 if k else 0.8)
    for t, v in ROWS:
        out = (t, v) in OUT
        c.circle(f(t, v), 0.055, n=14, fill=LIMIT if out else ANALYTE, color=None)
        if out:
            c.circle(f(t, v), 0.13, n=24, color=LIMIT, width=1.0)
    words(c, tuple(f(1980.2, 0.143)), "the years that set the limits", colour="mutedtext")
    words(c, tuple(f(1986.9, 0.143)), "the watch", colour="mutedtext")
    words(c, tuple(f(1977.6, 3 * S) + (0, 0.2)), "$+3s$", colour=LIMIT)
    words(c, tuple(f(1977.6, -3 * S) + (0, -0.25)), "$-3s$", colour=LIMIT)
    words(c, (1.6, 6.2), "difference of two kilograms, mg", pos="right", colour="mutedtext")
    words(c, (12.95, 0.25), "year", pos="left", colour="mutedtext")
