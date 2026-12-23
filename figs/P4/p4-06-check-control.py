"""P4, Chapter 6, fig:nev-check-control. Three profiles, to find the step that controls."""

from _p4_06 import FULL, HIDDEN, control2, hills, page

from chb.figlib import figure

SETS = ((0, 70, 40, 55, 10), (0, 50, 10, 75, -10), (0, 70, 35, 70, 5))
assert control2(SETS[0]) < 0.01 and control2(SETS[1]) > 0.99 and control2(SETS[2]) == 0.5


@figure("p4-06-check-control", size=(FULL, 2.2), kind="energy-profile",
        alt="Three energy profiles from A over B to C. Profile 1: passes at 70 and 55, valley at 40. Profile 2: passes at 50 and 75, valley at 10. Profile 3: both "
            "passes at 70, valley at 35.")
def profiles(c):
    page(c, FULL, 2.2)
    for i, lv in enumerate(SETS):
        x = 0.4 + 4.45 * i
        f = hills(c, (x, 0.35, x + 3.95, 4.6), lv, (-20, 90), axis=False, half=0.25)
        for k, pos in ((1, "above"), (2, "below"), (3, "above")):
            c.label(f(k, lv[k]), str(lv[k]), pos=pos, gap=3, tick=True)
        c.label(f(0, 0), "\\mathrm{A}\\ 0", pos="below", gap=3)
        c.label(f(2, lv[2]), "\\mathrm{B}", pos="above", gap=4, color=HIDDEN)
        c.label(f(4, lv[4]), "\\mathrm{C}", pos="below" if i != 1 else "above", gap=3)
        c.text((x + 1.97, 5.25), f"profile {i + 1}", pos="center")
