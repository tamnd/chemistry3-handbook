"""F1, Chapter 7, fig:req-generator-curve. The technetium after a wash, in percent of its highest amount."""

from _f1_07 import B, K1, K2, filled, top

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MARKS = ((6, "61"), (12, "88"), (24, "99.9"), (48, "84"), (72, "66"))
for t, words in MARKS:
    assert f"{filled(t):.{1 if '.' in words else 0}f}" == words
assert round(top(K1, K2), 1) == 22.8


@figure("f1-07-generator-curve", size=(FULL, 2.9), kind="graph",
        alt="Technetium in percent of its highest amount against the hours after the wash, 0 to 72. The curve rises fast, has 61 percent after "
            "6 hours, 88 after 12, is flat at its top at 22.8 hours, and falls slowly to 84 after 48 and 66 after 72 hours.")
def generator_curve(c):
    f = ph.Frame(c, (0, 72), (0, 112), box=(0, 0, 17.6, 7.0))
    f.axes("t", "", "h", "", xticks=(0, 6, 12, 24, 36, 48, 60, 72), yticks=(0, 25, 50, 75, 100), over=0.35)
    c.text((0.4, 7.5), "percent of the highest amount", pos="right", gap=0)
    c.curve(f.fn(filled), color=B, width=1.9)
    for t, words in MARKS:
        c.helper(f(t, 0), f(t, filled(t)))
        c.points([f(t, filled(t))], color=B, r=3)
        if t < 20:
            c.text(f(t + 1.1, filled(t) - 5), words, pos="right", gap=0, color=B)
        else:
            c.text(f(t, filled(t) + 7), words, color=B)
    c.view(-1.1, 19.6, -0.9, 8.0)
