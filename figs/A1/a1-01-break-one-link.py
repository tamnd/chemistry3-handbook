"""A1, Chapter 1, fig:qst-break. One link of the chain breaks: what happens to the result and to its bar."""

from _a1 import RIGHT, STRUT, WRONG, page, strip
from _a1_01 import W

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TRUTH, U = 20.0, 1.5
CASES = (("sample", "the driest corner", 12.0, U), ("prepare", "a third stays behind", TRUTH * 2 / 3, U), ("measure", "a restless detector", 22.0, 6.0),
         ("compare", "a weak standard", TRUTH / 0.8, U))
assert sum(u == U for *_, u in CASES) == 3 and all(abs(v - TRUTH) > 2 * u for _, _, v, u in CASES if u == U)


@figure("a1-01-break-one-link", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four small strips with one broken link each, and below them the result beside a dashed line for the truth at 20. Sample broken: 12, with a short "
            "bar. Prepare broken: 13, short bar. Measure broken: 22, with a long bar. Compare broken: 25, short bar.")
def broken(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 4), (0, 34), box=(1.0, 1.2, W - 0.25, 5.2))
    strip(c, 0.1, W - 0.35, 6.05, lit=(), h=0.7, broken=tuple(v for v, *_ in CASES))
    f.axes("", "", "", "", xticks=(), yticks=(0, 10, 20, 30), grid=False)
    c.segment(f(0, TRUTH), f(4, TRUTH), color="muted", width=1.0, dash="dashed")
    c.text(f(0.02, TRUTH), STRUT + "truth", pos="above right", color="mutedtext")
    for k, (verb, why, value, u) in enumerate(CASES):
        x, colour = k + 0.5, WRONG if u == U else RIGHT
        p = f(x, value)
        c.segment(f(x, value - u), f(x, value + u), color=colour, width=1.4)
        for s in (-1, 1):
            q = f(x, value + s * u)
            c.segment((q[0] - 0.13, q[1]), (q[0] + 0.13, q[1]), color=colour, width=1.4)
        c.circle(p, 0.1, n=24, fill=colour, color=None)
        c.text((p[0] + 0.25, p[1]), STRUT + rf"${value:.0f} \pm {u:g}$", pos="right", color=colour)
        c.text((p[0], 0.85), STRUT + verb)
        c.text((p[0], 0.35), STRUT + why, color="mutedtext")
