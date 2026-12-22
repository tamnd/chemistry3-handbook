"""F3, Chapter 8, fig:two-problem-two-studies. Two studies of the same thing, each with its range (made-up numbers)."""

import math

from _f3_08 import GAP

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

STUDIES = [("first study", 2.0, 0.9), ("second study", 1.6, 1.0)]           # gap and standard uncertainty, percent


def beyond(t):
    return math.erfc(abs(t) / math.sqrt(2))


assert [f"{beyond(g / u):.2f}" for _, g, u in STUDIES] == ["0.03", "0.11"]
BETWEEN = math.hypot(0.9, 1.0)
assert f"{BETWEEN:.2f} {0.4 / BETWEEN:.2f} {beyond(0.4 / BETWEEN):.2f}" == "1.35 0.30 0.77"
W = [1 / u ** 2 for _, _, u in STUDIES]
BOTH, U = sum(w * g for w, (_, g, _) in zip(W, STUDIES, strict=True)) / sum(W), 1 / math.sqrt(sum(W))
assert f"{BOTH:.2f} {U:.2f} {BOTH / U:.1f} {beyond(BOTH / U):.3f}" == "1.82 0.67 2.7 0.006"


@figure("f3-08-problem-two-studies", size=(WIDE, 1.1), aspect="auto", kind="graph",
        alt="Two ranges on an axis from minus 1 to 4 percent. The first study goes from 0.2 to 3.8 with its dot at 2.0, the second from "
            "minus 0.4 to 3.6 with its dot at 1.6. A dashed line stands at zero.")
def problem_two_studies(c):
    f = ph.Frame(c, (-3.4, 4.3), (-0.8, 2.7))
    c.path([f(-1, 0), f(4, 0)], width=0.8)
    c.path([f(0, 0), f(0, 2.5)], width=0.6, color="muted", dash="dashed")
    for v in range(-1, 5):
        c.tick(f(v, 0))
        c.text(f(v, 0), str(v).replace("-", "\u2212"), pos="below", gap=3)
    c.text(f(1.5, -1.45), "gain in yield, percent", pos="center")
    for (name, g, u), y in zip(STUDIES, (1.9, 0.85), strict=True):
        c.text(f(-3.3, y), name, pos="right", gap=0)
        c.segment(f(g - 1.96 * u, y), f(g + 1.96 * u, y), color=GAP, width=1.6)
        for v in (g - 1.96 * u, g + 1.96 * u):
            c.segment(f(v, y - 0.22), f(v, y + 0.22), color=GAP, width=1.0)
        c.point(f(g, y), color=GAP, r=2.0)
