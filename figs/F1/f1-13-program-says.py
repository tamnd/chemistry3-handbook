"""F1, Chapter 13, fig:num-program-says. B in the chain of Section 7.4, from backward steps of 4 minutes, then half the step and the formula."""

from _f1_13 import MINUS, PLUS, chain_backward, chain_exact

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LONG, SHORT = chain_backward(4.0, 8), chain_backward(2.0, 16)
assert [f"{max(s[1] for s in r):.3f}" for r in (LONG, SHORT)] == ["0.241", "0.265"] and f"{chain_exact(8.11)[1]:.3f}" == "0.296"


def smooth(points):
    """A smooth line through the points (Catmull and Rom), as a program for graphs draws it."""
    p = [points[0], *points, points[-1]]
    out = []
    for i in range(1, len(p) - 2):
        for k in range(16):
            u = k / 16
            out.append(tuple(0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)
                             for a, b, c, d in zip(p[i - 1], p[i], p[i + 1], p[i + 2])))
    return [*out, points[-1]]


@figure("f1-13-program-says", size=(FULL, 2.5), kind="graph",
        alt="Two plots of the share of B against the time from 0 to 32 minutes. Left: one smooth curve that rises to 0.24 near 10 minutes and falls. "
            "Right: the same curve, above it the curve with half the step with its top at 0.265, and above both the formula with its top at 0.296.")
def program_says(c):
    for x0, words in ((0, "what the program draws"), (11.0, "what it did not tell you")):
        f = ph.Frame(c, (0, 32), (0, 0.34), box=(x0, 0, x0 + 8.4, 6.2))
        f.axes("t", r"\mathrm{share\ of\ B}", "min", "", xticks=(0, 10, 20, 30), yticks=(0, 0.1, 0.2, 0.3), over=0.2)
        if x0:
            c.curve(f.fn(lambda t: chain_exact(t)[1], 0, 32), color="ink", width=1.7)
            c.curve([f(*q) for q in smooth([(2 * i, s[1]) for i, s in enumerate(SHORT)])], color=MINUS, width=1.5)
            c.text(f(11.4, 0.302), "formula", pos="right", gap=0)
            c.text(f(17.0, 0.222), "half the step", pos="right", gap=6, color=MINUS)
            c.text(f(8.0, 0.13), "the same curve", pos="right", gap=0, color=PLUS)
        c.curve([f(*q) for q in smooth([(4 * i, s[1]) for i, s in enumerate(LONG)])], color=PLUS, width=1.7)
        c.text((x0 + 4.2, -1.45), words, pos="center")
    c.view(-1.0, 20.8, -1.8, 7.1)
