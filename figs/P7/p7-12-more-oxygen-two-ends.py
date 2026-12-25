"""P7, Chapter 12, fig:pou-more-oxygen-two-ends. Little and much oxygen at a metal without a skin and at one that can get it."""

from _p7 import STRUT, page
from _p7_12 import A2, B1, MARK, OXIDIZED, TAKER, current, dissolve, nose, oxygen, rest, say

from chb.figlib import FULL, figure

LITTLE, MUCH = 5, 50


def meet(fun, e0, e1, ceiling):
    """The potential between e0 and e1 at which fun gives what oxygen takes."""
    for _ in range(60):
        e = (e0 + e1) / 2
        e0, e1 = (e, e1) if (fun(e) < oxygen(e, ceiling)) == (fun(e0) < oxygen(e0, ceiling)) else (e0, e)
    return e0


LOW, HIGH, KEPT = meet(nose, -0.6, -0.32, LITTLE), meet(nose, 0, 0.6, MUCH), meet(nose, 0, 0.6, LITTLE)
assert abs(nose(LOW) - LITTLE) < 0.01 and round(nose(HIGH), 2) == 0.1 == round(nose(KEPT), 2) and round(HIGH, 2) == round(A2 + B1, 2)


@figure("p7-12-more-oxygen-two-ends", size=(FULL, 2.9), kind="graph",
        alt="Two graphs with the same two dashed lines of oxygen, with ceilings at 5 and 50. Left: the rising line of iron crosses them at 5 and at 50. Right: the metal rises to a nose at 10, "
            "falls and stays flat at 0.1. The lower oxygen line meets it before the nose at 5, the upper one only on the flat part at 0.1.")
def ends(c):
    page(c, FULL, 2.9)
    for k, title in enumerate(("iron without a skin", "a metal that can get a skin")):
        x = 1.5 + 6.7 * k
        f = current(c, (x, 1.2, x + 5.1, 5.6), xr=(-0.7, 0.6), yr=(-2, 2), xt=(-0.6, -0.2, 0.2, 0.6), yt=(-2, -1, 0, 1, 2), names=k == 0)
        c.text((x - 0.1, 6.8), STRUT + title, pos="right", gap=0)
        for j in (LITTLE, MUCH):
            f.curve(c, lambda e, j=j: oxygen(e, j), -0.7, 0.6, color=TAKER, width=1.4, dash="dashed")
        f.curve(c, nose if k else dissolve, -0.7, 0.6, color=OXIDIZED, width=1.9)
        for e, j in (((LOW, LITTLE), (HIGH, nose(HIGH))) if k else ((rest(LITTLE), LITTLE), (rest(MUCH), MUCH))):
            c.circle(f.at(e, j), 0.12, color="accent", fill="accent", layer=MARK)
        say(c, f.at(-0.11, MUCH), "much oxygen", pos="below", gap=3, color=TAKER)
        say(c, f.at(-0.015, LITTLE), "little oxygen", pos="below", gap=3, color=TAKER)
