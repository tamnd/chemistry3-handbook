"""O1, Chapter 7, fig:hil-ratio-from-two-hills. One valley with a pass on each side, and two streams with their widths in the ratio.
The shares are checked with the step by step sum of the two reactions."""

import math

from _o1_07 import HIGH, HILL, LOW, R, ground, page, smooth

from chb.figlib import FULL, figure

DIFF = 5.7
RATIO = math.exp(DIFF / (R * 298.15))
A, B, C = 1.0, 0.0, 0.0                               # step by step: the ratio of the products is the same at each time
for _ in range(20000):
    b, x = RATIO * A * 1e-4, A * 1e-4
    A, B, C = A - b - x, B + b, C + x
    assert abs(B / C - RATIO) < 1e-9
assert f"{RATIO:.0f}" == "10"


@figure("o1-07-ratio-from-two-hills", size=(FULL, 3.1), kind="energy-profile",
        alt="A valley A in the middle with a pass on each side. The pass to the left is 5.7 kilojoule per mole lower, and a broad stream goes over it to B. "
            "Over the higher pass to the right goes a thin stream to C. The numbers are ten and one.")
def hills(c):
    page(c, FULL, 3.1)
    base, k = 0.5, 0.055                                  # cm for each kJ/mol
    foot = 2.3
    left, right = foot + 60 * k, foot + (60 + 3 * DIFF) * k   # the difference is drawn three times larger, and the figure says so
    pts = smooth([(0.3, 1.4), (1.2, 1.4), (3.7, left), (6.7, foot), (9.8, right), (12.3, 1.1), (13.2, 1.1)])
    ground(c, pts, base, HILL, 0.9)
    c.path(pts, color=HILL, width=1.4)
    for a, b, share, ink in ((3.7, 1.3, 10, LOW), (9.8, 12.2, 1, HIGH)):
        w = 0.045 * share
        top = left if a < 6 else right
        sign = -1 if a < 6 else 1
        way = [p for p in smooth([(6.7, foot), (a, top), (b, 1.4 if a < 6 else 1.1)], 60)]
        up = [(x, y + 0.08 + w) for x, y in way]
        down = [(x, y + 0.08) for x, y in way]
        c.path(up + down[::-1], closed=True, color=None, fill=ink)
        x, y = way[-1]
        c.polygon([(x, y - 0.02), (x, y + 0.24 + w), (x + sign * 0.35, y + 0.1 + w / 2)], color=ink, fill=ink, width=0.4)
    c.text((6.7, foot - 0.2), "A", pos="below", gap=3)
    c.text((0.75, 1.4), "B", pos="below", gap=3)
    c.text((12.75, 1.1), "C", pos="below", gap=3)
    c.text((3.7, left + 0.6), "10 molecules", pos="above", gap=3, color=LOW)
    c.text((9.8, right + 0.15), "1 molecule", pos="above", gap=3, color=HIGH)
    c.path([(3.9, left), (7.6, left)], color="muted", width=0.5, dash="dashed")
    c.path([(7.3, right), (9.6, right)], color="muted", width=0.5, dash="dashed")
    c.path([(7.5, left), (7.5, right)], color="ink", width=0.9)
    for y, d in ((left, 0.14), (right, -0.14)):
        c.path([(7.42, y + d), (7.5, y), (7.58, y + d)], color="ink", width=0.9)
    c.label((7.4, (left + right) / 2), r"5.7\,\mathrm{kJ/mol}", pos="left", gap=3)
