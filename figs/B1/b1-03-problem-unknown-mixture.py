"""B1, Chapter 3, fig:ami-problem-strip. A strip of paper with four spots at pH 6.0. The distances are invented."""

from _b1 import STRUT, badge, page, tint
from _b1_03 import bar
from _b1_numbers import charge

from chb.figlib import FULL, figure

SPOTS = {"1": ("Asp", -38), "2": ("Gly", 0), "3": ("His", 19), "4": ("Lys", 39)}          # mm from the line, invented


@figure("b1-03-problem-unknown-mixture", size=(FULL, 1.75), kind="drawing",
        alt="A strip of paper between a plus plate at the left and a minus plate at the right, with a scale in millimetres. Spot 1 is 38 millimetres from "
            "the start line on the side of the plus plate, spot 2 is on the line, spot 3 is 19 and spot 4 is 39 millimetres away on the side "
            "of the minus plate.")
def draw(c):
    page(c, FULL, 1.75)
    z = [charge(n, 6.0) for n, _ in SPOTS.values()]
    assert z[0] < -0.9 and abs(z[1]) < 0.01 and 0.4 < z[2] < 0.6 and z[3] > 0.95
    x, mm = 6.73, 0.115
    bar(c, 0.75, 1.5, 11.96, 1.9, "muted", "#FBFAF4", 0.8)
    for u, kind in ((0.4, "plus"), (12.71, "minus")):
        bar(c, u, 1.3, 0.35, 2.3, "ink", tint("ink", 0.7), 0.8)
        badge(c, kind, u + 0.17, 4.0, 0.17)
    c.segment((x, 1.5), (x, 3.4), color="mutedtext", width=0.8, dash="dashed")
    for k, (_, d) in SPOTS.items():
        q = (x + mm * d, 2.35)
        c.circle(q, 0.27, n=48, fill="#B79AC8", color="#7E5A94", width=0.7)
        c.text((q[0] + (0.3 if d == 0 else 0), 3.0), STRUT + k)
    c.segment((x - 50 * mm, 1.0), (x + 50 * mm, 1.0), color="ink", width=0.9)
    for d in range(-50, 51, 10):
        c.segment((x + d * mm, 1.0), (x + d * mm, 1.12), color="ink", width=0.9)
        c.text((x + d * mm, 1.0), f"{abs(d)}", pos="below", gap=3)
    c.text((x, 0.28), STRUT + "distance from the line in mm", color="mutedtext")
