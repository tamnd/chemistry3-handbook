"""P2, Chapter 1, fig:eqp-unreacted-left-over. A box with too much oxygen, before and after hydrogen burns in it."""

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

ALT = ("Two boxes. Before: four hydrogen molecules and four oxygen molecules. After: four water molecules and two oxygen "
       "molecules, which are ringed. The first row under the boxes counts the box: 4 H2 and 4 O2 give 4 H2O and 2 O2. The second row "
       "takes away the two O2 that did nothing: 4 H2 and 2 O2 give 4 H2O. The third row divides by two: 2 H2 and O2 "
       "give 2 H2O.")

LEFT, RIGHT = {"H2": 2, "O2": 1}, {"H2O": 2}
BEFORE = {"H2": 4, "O2": 4}
AFTER = ch.react(BEFORE, LEFT, RIGHT)
assert AFTER == {"H2O": 4, "O2": 2}


@figure("p2-01-unreacted-left-over", size=(FULL, 2.9), alt=ALT, kind="particles")
def unreacted_left_over(c):
    r = 0.3
    for x, words, contents, seed in ((0, "before", BEFORE, 5), (8.4, "after", AFTER, 17)):
        v = ch.box(c, x, 0, x + 6.4, 3.4)
        ch.fill(c, v, contents, r=r, seed=seed, gap=0.35)
        c.text((x + 3.2, 3.75), words)
        if x:
            for s, px, py in v.places:
                if s == "O2":
                    c.circle((px, py), 0.72, color="muted", width=0.9)
    c.arrow((6.75, 1.7), (8.05, 1.7), width=1.2)
    rows = [("the box", BEFORE, {"H2O": 4, "O2": 2}), ("what took part", {"H2": 4, "O2": 2}, {"H2O": 4}),
            ("the equation", LEFT, RIGHT)]
    for i, (words, a, b) in enumerate(rows):
        y = -0.85 - 0.85 * i
        ch.conserved(a, b)
        if i == 2:
            c.rounded_rect(-0.2, y - 0.38, 15.0, y + 0.38, 0.1, color=None, fill=tint("ink", 0.92))
        c.text((0, y), words, pos="right", gap=0)
        c.label((7.7, y), ch.terms(a), pos="left", gap=0)
        c.arrow((8.0, y), (9.0, y), width=0.9)
        c.label((9.3, y), ch.terms(b), pos="right", gap=0)
