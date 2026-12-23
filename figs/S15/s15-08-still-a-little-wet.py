"""S15, Chapter 8, fig:yld-still-a-little-wet. The mass of the powder as it dries, a model. The moving twin is interactive/still-a-little-wet."""

from _s15 import MARK, STRUT, WATER, page

from chb.figlib import FULL, figure

MASS = lambda t: 0.87 + 0.25 * 2.0 ** (-t)
assert [f"{MASS(t):.2f}" for t in (0, 2, 4, 6, 8)] == ["1.12", "0.93", "0.89", "0.87", "0.87"]
X, Y = lambda t: 1.9 + 1.15 * t, lambda m: 0.95 + 9.0 * (m - 0.80)      # cm on the page


@figure("s15-08-still-a-little-wet", size=(FULL, 2.1), kind="graph",
        alt="A graph. To the right the hours from 0 to 8, up the mass from 0.80 to 1.15 g, and at the right edge the yield in percent. The curve begins at 1.12 g, falls fast and then slowly, and comes close to a dashed line at 0.87 g. "
            "It crosses the promise of 1.00 g after about one hour. Points at 0, 2, 4, 6 and 8 hours: 1.12, 0.93, 0.89, 0.87 and 0.87 g.")
def f(c):
    page(c, FULL, 2.1)
    for k in range(8):
        m = 0.80 + 0.05 * k
        c.segment((X(0), Y(m)), (X(8), Y(m)), color="light", width=0.5)
        if k % 2 == 0:
            c.text((X(0) - 0.08, Y(m)), f"{m:.2f}", pos="left", gap=1)
            c.text((X(8) + 0.08, Y(m)), f"{100 * m:.0f}", pos="right", gap=1)
    for t in range(9):
        c.segment((X(t), Y(0.80)), (X(t), Y(0.80) - 0.08), width=0.7)
        c.text((X(t), Y(0.80) - 0.1), str(t), pos="below", gap=1)
    c.segment((X(0), Y(0.80)), (X(8), Y(0.80)), width=1.0)
    c.segment((X(0), Y(0.80)), (X(0), Y(1.15)), width=1.0)
    c.segment((X(8), Y(0.80)), (X(8), Y(1.15)), width=1.0)
    c.segment((X(0), Y(1.0)), (X(8), Y(1.0)), color=MARK, width=1.3, dash="dashed")
    c.text((X(5.6), Y(1.0) + 0.2), "the promise, 1.00 g", color=MARK)
    c.segment((X(0), Y(0.87)), (X(8), Y(0.87)), color="muted", width=1.0, dash="dashed")
    c.text((X(1.35), Y(0.87) - 0.22), "the dry chalk, 0.87 g", color="mutedtext")
    c.path([(X(k / 20), Y(MASS(k / 20))) for k in range(161)], color=WATER, width=1.8)
    for t in (0, 2, 4, 6, 8):
        c.circle((X(t), Y(MASS(t))), 0.075, n=16, width=0.8, color=WATER, fill="white")
    c.text((X(4), 0.2), STRUT + "time in hours")
    c.text((1.0, Y(1.15) + 0.35), STRUT + "mass in g")
    c.text((X(8) + 0.2, Y(1.15) + 0.35), STRUT + r"yield in \%")
