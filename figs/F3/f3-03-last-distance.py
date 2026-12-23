"""F3, Chapter 3, fig:sca-last-distance. Four distances from the mean end to end: the fifth has to lead back to zero."""

from _f3_03 import FIVE, MEAN, READ, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

D = [round(v - mean(FIVE)) for v in FIVE]          # in thousandths of one percent
assert D == [0, 2, -1, 2, -3] and sum(D) == 0
WORDS = ["first", "second", "third", "fourth", "fifth"]


@figure("f3-03-last-distance", size=(WIDE, 2.35), aspect="auto", kind="drawing",
        alt="Five distances from the mean as steps along an axis from zero, one row for each. The first is zero, a dot. "
            "The second goes 2 to the right, the third 1 to the left, the fourth 2 to the right, and ends at 3. The fifth "
            "arrow is dashed and red. It goes 3 to the left and ends at zero again.")
def last_distance(c):
    f = ph.Frame(c, (-2.6, 5.2), (-0.5, 5.6))
    for x in range(-1, 5):
        c.segment(f(x, 0.45), f(x, 5.45), color="muted", width=0.9 if x == 0 else 0.35)
        c.text(f(x, 0.1), f"{x:+d}".replace("-", "\u2212") if x else "0", gap=0)
    c.text(f(1.5, -0.5), "sum of the distances so far, in 0.001 percent", gap=0)
    at = 0
    for k, d in enumerate(D):
        y = 5 - k
        last = k == 4
        colour = MEAN if last else READ
        c.text(f(-2.6, y), WORDS[k], pos="right", gap=0, color=colour)
        if d == 0:
            c.point(f(at, y), color=colour, r=2.6)
            c.text(f(at + 0.2, y), "0", pos="right", gap=0, color=colour)
        else:
            c.path([f(at, y), f(at + d, y)], color=colour, width=1.8, dash="dashed" if last else None, arrow="->")
            c.text(f(max(at, at + d) + 0.2, y), f"{d:+d}".replace("-", "\u2212"), pos="right", gap=0, color=colour)
        if k < 4 and k > 0:
            c.segment(f(at + d, y), f(at + d, y - 1), color=READ, width=0.5, dash="dotted")
        at += d
    assert at == 0
    c.text(f(3.75, 1), "no choice left", pos="right", gap=0, color=MEAN)
