"""F4, Chapter 3, fig:sal-epsom-curve. The water of Epsom salt on heating, from data/F4/epsomite-2007/extract/curve.csv."""

import csv

from _f4_tags import COUNT, MARK, tint

from chb.figlib import FULL, figure

WATER, DRY = 18.015, 120.361             # g/mol: water, and magnesium sulfate without it
FULL_MASS = DRY + 7 * WATER

with open("data/F4/epsomite-2007/extract/curve.csv", newline="", encoding="utf-8") as f:
    CURVE = [(int(r["temperature_c"]), float(r["mass_left_percent"])) for r in csv.DictReader(f)]
N = [(t, (m * FULL_MASS / 100 - DRY) / WATER) for t, m in CURVE]
LOSS = [(a[0], b[0], a[1] - b[1]) for a, b in zip(N, N[1:])]
assert [round(x, 2) for _, _, x in LOSS if x > 1] == [1.31, 1.42]
assert round(dict(N)[240], 2) == 0.93 and round(dict(N)[360], 2) == 0.05
assert max((x for a, _, x in LOSS if a >= 240)) == next(x for a, _, x in LOSS if a == 260)      # the second hill


@figure("f4-03-epsom-curve", size=(FULL, 2.5), aspect="auto", panels=2, kind="graph",
        alt="Two graphs against the temperature from 40 to 360 degrees Celsius. (a) The number of waters for each magnesium "
            "ion falls slowly from 7 to 6.5 at 100 degrees, then fast to 1.1 at 220 degrees, is nearly level at 0.9, and "
            "falls slowly to 0 at 360 degrees. It passes 6 without a halt. (b) Bars for the water that leaves in each 20 "
            "degrees: a high hill with its top of 1.4 between 140 and 160, a valley of 0.14 at 230, and a low hill with "
            "its top of 0.26 between 260 and 280.")
def epsom_curve(left, right):
    left.view(-15, 372, -1.45, 8.3)
    for n in (6, 1):
        left.segment((40, n), (360, n), color="muted", width=0.7, dash="dashed")
    left.axes(40, 360, 0, 7, xlabel=r"\text{°C}", ylabel=r"\text{waters}", xticks=(40, 120, 200, 280, 360),
              yticks=(0, 1, 6, 7), origin=(40, 0), over=0.2)
    left.path(N, color=MARK, width=1.4)
    for p in N:
        left.point(p, color=MARK, r=1.4)
    left.text((200, 5.2), "six leave here", pos="right", gap=0)
    left.text((258, 1.75), "the last one", pos="right", gap=0)
    right.view(-15, 372, -0.31, 1.78)
    for a, b, x in LOSS:
        right.polygon([(a, 0), (b, 0), (b, x), (a, x)], fill=tint(MARK if b <= 240 else COUNT, 0.55), color="ink", width=0.7)
    right.axes(40, 360, 0, 1.5, xlabel=r"\text{°C}", ylabel=r"\text{waters lost}", xticks=(40, 120, 200, 280, 360),
               yticks=(0, 0.5, 1, 1.5), origin=(40, 0), over=0.2)
    right.text((205, 1.15), "first hill", pos="right", gap=0, color=MARK)
    right.text((255, 0.42), "second hill", pos="right", gap=0, color=COUNT)
