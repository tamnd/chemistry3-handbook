"""E1, Chapter 3, fig:tee-exr-trials. New holes per child in two invented trials of two years."""

from _e1 import tint
from _e1_03 import FLUORIDE, STRUT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TRIALS = (("company A", 2.0, 1.5), ("company B", 0.40, 0.28))
assert [round(100 * (1 - b / a)) for _, a, b in TRIALS] == [25, 30]


@figure("e1-03-problem-two-trials", size=(FULL, 2.1), kind="graph",
        alt="Four bars of new holes per child in two years. Company A: 2.0 without its paste and 1.5 with it. Company B: 0.40 without its paste and 0.28 with it.")
def trials(c):
    f = ph.Frame(c, (0, 10), (0, 2.5), box=(0, 0, 12.2, 3.7))
    f.axes(None, None, xticks=[], yticks=[0, 0.5, 1, 1.5, 2, 2.5])
    for k, (name, a, b) in enumerate(TRIALS):
        for j, v in enumerate((a, b)):
            x = 1.2 + 4.6 * k + 1.35 * j
            colour = FLUORIDE if j else "#6B7280"
            c.path([f(x, 0), f(x + 1.05, 0), f(x + 1.05, v), f(x, v)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.5))
            c.text(f(x + 0.525, v), STRUT + (f"{v:.1f}" if k == 0 else f"{v:.2f}"), pos="above", gap=3)
            c.text(f(x + 0.525, 0), STRUT + ("with" if j else "without"), pos="below", gap=4)
        c.text((f(2.4 + 4.6 * k, 0)[0], -0.85), STRUT + name)
    c.text((0.1, 4.1), STRUT + "new holes per child in two years", pos="right", gap=0)
    c.view(-0.95, 12.5, -1.1, 4.35)
