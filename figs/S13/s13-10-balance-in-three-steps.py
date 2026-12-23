"""S13, Chapter 10, fig:tre-balance-in-three-steps. Sodium oxide and water: write, count, put a number in front."""

from _s13 import page
from _s13_10 import DOWN

from chb.figlib import FULL, figure, tint

LEFT = {"Na": 2, "O": 2, "H": 2}                       # Na2O and H2O
ONE = {"Na": 1, "O": 1, "H": 1}                        # one NaOH
assert LEFT == {s: 2 * n for s, n in ONE.items()}
BAD = "#B3471B"


@figure("s13-10-balance-in-three-steps", size=(FULL, 2.35), kind="drawing",
        alt="Three steps. Step 1, write: Na2O plus H2O gives NaOH. Step 2, count: left 2 Na, 2 O, 2 H, right 1 Na, 1 O, 1 H, which is not the "
            "same. Step 3, put a 2 in front of NaOH and count again: 2 Na, 2 O, 2 H on both sides.")
def steps(c):
    page(c, FULL, 2.35)
    head = r"\mathrm{Na_2O} + \mathrm{H_2O} \rightarrow "
    rows = ((5.0, "1. Write", head + r"\mathrm{NaOH}", None), (3.45, "2. Count", None, ONE), (1.3, "3. Number", head + r"2\,\mathrm{NaOH}", LEFT))
    for y, word, line, right in rows:
        c.text((0.3, y), word, pos="right")
        if line:
            c.label((2.8, y), line, pos="right", size="large")
    for y, right in ((3.45, ONE), (1.3, LEFT)):
        good = right == LEFT
        x0 = 2.8 if not good else 8.6
        for i, s in enumerate(LEFT):
            x = x0 + 1.62 * i
            colour = DOWN if good else BAD
            c.rounded_rect(x, y - 0.38, x + 1.42, y + 0.38, 0.08, color=colour, width=0.8, fill=tint(colour, 0.9))
            c.label((x + 0.71, y), rf"\mathrm{{{s}}}\ {LEFT[s]} {'=' if good else chr(92) + 'neq'} {right[s]}", pos="center", size="footnotesize")
        c.text((x0 + 5.1, y) if not good else (x0, y + 0.78), "left and right are not equal" if not good else "count again: equal",
               pos="right", color="mutedtext")
