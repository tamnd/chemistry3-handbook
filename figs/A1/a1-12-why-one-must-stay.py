"""A1, Chapter 12, fig:elc-shore. The same difference between two heights that both move, and against a shore."""

from _a1_12 import ANALYTE, STRUT, TITRANT, math, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LOW = lambda t: 1.35 - 0.95 * t + 0.12 * math.sin(7 * t)
HIGH = lambda t: 2.35 + 0.25 * t + 0.10 * math.sin(6 * t + 1)
GAP = lambda t: HIGH(t) - LOW(t)


@figure("a1-12-why-one-must-stay", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Left: two wavy curves, one rising a little and one falling, and the difference between them grows. Right: a flat line called the shore, and one curve above it that rises. The difference "
            "at the start and at the end is the same as at the left.")
def shore(c):
    page(c, FULL, 2.3)
    for x0, words, low, high in ((0.75, "two boats: who has moved?", LOW, HIGH), (7.45, "one boat and the shore", lambda t: 0.6, lambda t: 0.6 + GAP(t))):
        f = ph.Frame(c, (0, 1), (0, 3.1), box=(x0, 0.75, x0 + 5.6, 5.0))
        c.path([f(0, 3.1), f(0, 0), f(1, 0)], color="ink", width=1.0)
        c.text((x0 + 2.8, 5.45), STRUT + words)
        c.text((x0 + 5.6, 0.4), STRUT + "time", pos="left", gap=0, color="mutedtext")
        still = x0 > 5
        if still:
            c.polygon([f(0, 0), f(1, 0), f(1, 0.6), f(0, 0.6)], fill="#EDE7D9", color=None, layer=0)
        c.path(f.fn(low), color="ink" if still else TITRANT, width=1.8)
        c.path(f.fn(high), color=ANALYTE, width=1.8)
        for t in (0.07, 0.95):
            c.arrow(f(t, low(t)), f(t, high(t)), color="ink", width=1.0, both=True)
        c.text(f(0.5, high(0.5)) + (0, 0.35), STRUT + ("the boat" if still else "boat 2"), color=ANALYTE)
        c.text(f(0.5, low(0.5)) + (0, -0.35), STRUT + ("the shore" if still else "boat 1"), color="ink" if still else TITRANT)
