"""P4, Chapter 6, fig:nev-error-slowest. Two profiles with the same first pass and different second passes."""

from _p4_06 import FULL, HIDDEN, USED, control2, hills, page

from chb.figlib import figure

SETS = ((0, 80, 40, 65, 10), (0, 80, 60, 90, 10))
assert control2(SETS[0]) < 0.01 and control2(SETS[1]) > 0.98
assert all(s[1] - s[0] > s[3] - s[2] for s in SETS)


@figure("p4-06-error-slowest-number", size=(FULL, 2.4), kind="energy-profile",
        alt="Two energy profiles in kJ/mol. Both have the first pass at 80. Left, the valley lies at 40 and the second pass at 65; a dashed line runs through the first pass: step 1 controls. "
            "Right, the valley lies at 60 and the second pass at 90; the dashed line runs through the second pass: step 2 controls.")
def two(c):
    page(c, FULL, 2.4)
    for i, lv in enumerate(SETS):
        x = 0.3 + 6.7 * i
        f = hills(c, (x, 0.35, x + 6.2, 4.9), lv, (-12, 100), axis=False)
        high = 1 if lv[1] > lv[3] else 3
        c.path([f(-0.3, lv[high]), f(4.3, lv[high])], color=HIDDEN, width=0.9, dash="dashed")
        for k, pos in ((1, "above"), (2, "below"), (3, "above")):
            c.label(f(k, lv[k]), str(lv[k]), pos=pos, gap=2 if k != high and pos == "above" else 4, tick=True, color=HIDDEN if k == high else "ink")
        c.label(f(0, 0), "\\mathrm{A}", pos="below", gap=3)
        c.label(f(2, lv[2]), "\\mathrm{B}", pos="above", gap=4)
        c.label(f(4, lv[4]), "\\mathrm{C}", pos="below", gap=3)
        c.text((x + 3.1, 5.6), f"step {1 if high == 1 else 2} controls", pos="center", color=USED if high == 1 else HIDDEN)
