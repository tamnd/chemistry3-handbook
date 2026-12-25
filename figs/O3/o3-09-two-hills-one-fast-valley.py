"""O3, Chapter 9, fig:cuh-two-hills-one-fast-valley. Two valleys, a low hill between them, two high passes, one arrow."""

from _o3_09 import A_INK, B_INK, GREY, hills, level, model, page, ratio, say

from chb.figlib import FULL, figure

VA, VB, DOOR, TA, TB = 0, 6, 32, 80, 74
assert round(ratio(TA - TB)) == 11 and round(ratio(VB - VA)) == 11


@figure("o3-09-two-hills-one-fast-valley", size=(FULL, 3.1), kind="energy-profile",
        alt="An energy curve. In the middle two valleys: A at 0 and B at 6 kilojoules per mole, with a low hill between them. On the left "
            "a pass at 80 leads down to the product P A, on the right a pass at 74 leads down to the product P B. Lines from the two tops "
            "meet in the middle, where one arrow marks the gap of 6, a factor of eleven.")
def views(c):
    page(c, FULL, 3.1)
    f = hills(c, (1.0, 0.95, 12.6, 6.4), VA, VB, DOOR, TA, TB, -34, 90, width=1.9)
    top, low_ = f(2, TA), f(8.4, TB)
    level(c, tuple(top), (f(6.0, 0)[0], top[1]))
    level(c, tuple(low_), (f(4.6, 0)[0], low_[1]))
    x = f(5.2, 0)[0]
    c.arrow((x, top[1] + 0.75), (x, top[1] + 0.02), color="accent", width=1.6)
    c.arrow((x, low_[1] - 0.75), (x, low_[1] - 0.02), color="accent", width=1.6)
    say(c, x, top[1] + 1.5, r"$\Delta\Delta G^\ddagger = " + str(TA - TB) + r"$ kJ/mol", color="accent")
    say(c, x, top[1] + 1.05, "this decides", color="accent")
    say(c, *(f(2, TA) + (0, 0.35)), "pass A, 80", color=A_INK)
    say(c, *(f(8.4, TB) + (0, 0.35)), "pass B, 74", color=B_INK)
    for x, v, ink in ((4, VA, A_INK), (6.4, VB, B_INK)):
        say(c, f(x, 0)[0], f(0, v)[1] - 0.72, str(v), color=ink)
    say(c, f(5.2, 0)[0], f(0, DOOR)[1] + 0.3, "door", color="mutedtext")
    c.arrow((0.55, 0.9), (0.55, 6.3), color=GREY, width=0.9)
    say(c, 0.4, 7.2, "$G$, kJ/mol", pos="right", color="mutedtext")
    model(c, 13.3, 0.25)
