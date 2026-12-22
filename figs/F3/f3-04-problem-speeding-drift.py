"""F3, Chapter 4, fig:tru-problem-speeding-drift. The order ABBA with a steady drift and with one that speeds up."""

from _f3_04 import LATER, READ, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ORDER = "ABBA"
STEADY, FASTER = [k for k in range(4)], [k * k for k in range(4)]
for _v, _left in ((STEADY, 0.0), (FASTER, -2.0)):
    assert mean([v for v, n in zip(_v, ORDER, strict=True) if n == "B"]) - mean(
        [v for v, n in zip(_v, ORDER, strict=True) if n == "A"]) == _left


@figure("f3-04-problem-speeding-drift", size=(FULL, 2.2), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two graphs of the error against the number k of the weighing, 0 to 3, with the letters A, B, B, A at the "
            "points. Left, the points lie on a straight line: 0, g, 2g, 3g. Right, on a curve that gets steeper: 0, h, 4h, 9h.")
def problem_speeding_drift(cs):
    for c, v, unit, words in zip(cs, (STEADY, FASTER), "gh", ("steady", "speeding up"), strict=True):
        top = v[-1]
        f = ph.Frame(c, (-0.3, 3.4), (-0.06 * top, 1.15 * top))
        f.axes("k", "", xticks=range(4), yticks=v, yticklabels=["0", rf"${unit}$" if v[1] == 1 else ""] + [
            rf"${n}{unit}$" for n in v[2:]], over=(0, 0))
        p = 1 if unit == "g" else 2
        c.path([f(3 * i / 40, (3 * i / 40) ** p) for i in range(41)], color="muted", width=0.8, dash="dashed")
        for k, (y, n) in enumerate(zip(v, ORDER, strict=True)):
            colour = READ if n == "A" else LATER
            c.point(f(k, y), color=colour, r=2.9)
            c.text(f(k, y), n, pos="above", gap=4, color=colour)
        c.text(f(-0.3, 1.24 * top), "error", pos="right", gap=0)
        c.caption = words
