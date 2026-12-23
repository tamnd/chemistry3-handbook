"""S13, Chapter 7, fig:roo-lab-rings-and-hits. The home lab: a hand over a target on the floor, and the target after 60 simulated
drops."""

from _s13 import page
from _s13_07_lab import DROPS

from chb.figlib import FULL, figure, tint

SKIN, BALL = "#9A6B4F", "#1D4ED8"


@figure("s13-07-lab-rings-and-hits", size=(FULL, 2.75), kind="apparatus",
        alt="Left, from the side: a person stands beside a target of paper that is taped to the floor, and holds a small damp ball at the height of the "
            "chest over the middle. A dashed line shows the fall. Right, from above: five numbered rings, each 3 centimetres wide, with 60 small crosses. "
            "The crosses lie closest together in the middle.")
def lab(c):
    page(c, FULL, 2.75)
    floor = 0.75
    c.segment((0.1, floor), (6.3, floor), color="ink", width=1.4)
    # The person, from simple round parts.
    grey = tint("#374151", 0.55)
    c.circle((1.2, 5.9), 0.42, fill=grey, color="ink", width=0.8)
    c.rounded_rect(0.75, 2.95, 1.65, 5.35, 0.3, color="ink", width=0.8, fill=grey)
    for x in (0.8, 1.25):
        c.rounded_rect(x, floor + 0.02, x + 0.35, 3.1, 0.1, color="ink", width=0.8, fill=grey)
    c.path([(1.5, 5.0), (3.75, 4.75), (3.75, 4.5), (1.5, 4.6)], closed=True, color="ink", width=0.8, fill=grey, layer=2)
    # The ball, its fall and the target from the side.
    c.circle((3.85, 4.4), 0.17, fill=tint(BALL, 0.6), color=BALL, width=0.9, layer=3)
    c.arrow((3.85, 4.15), (3.85, floor + 0.15), color="mutedtext", width=0.8, dash="dashed")
    c.segment((2.85, floor + 0.06), (4.85, floor + 0.06), color=BALL, width=2.4)
    for x in (2.75, 4.95):
        c.segment((x - 0.2, floor + 0.09), (x + 0.2, floor + 0.09), color="#B45309", width=2.4)
    c.text((4.1, 4.45), "damp soft ball", pos="right", gap=2)
    c.text((4.0, 2.75), "let go, do", pos="right", gap=3)
    c.text((4.0, 2.33), "not throw", pos="right", gap=3)
    c.text((3.85, 0.33), "target, taped down on all sides", pos="center")
    # The target from above.
    x, y, s = 10.0, 3.55, 3.05 / 15
    c.path([(x - 3.3, y - 3.3), (x + 3.3, y - 3.3), (x + 3.3, y + 3.3), (x - 3.3, y + 3.3)], closed=True, color="muted", width=0.6, fill="white", layer=0)
    for k in range(5, 0, -1):
        c.circle((x, y), 3 * k * s, color="muted", width=0.8, fill=tint("#0F6868", 0.82 if k % 2 else 0.95), layer=1)
        # The 1 stands in the largest gap between the crosses of ring 1.
        spot = (x, y - (3 * k - 1.5) * s) if k > 1 else (x + 0.7 * s, y + 0.8 * s)
        c.label(spot, str(k), pos="center", size="footnotesize", color="mutedtext")
    for u, v in DROPS:
        a, b, d = x + s * u, y + s * v, 0.065
        c.segment((a - d, b - d), (a + d, b + d), color=BALL, width=0.9, layer=3)
        c.segment((a - d, b + d), (a + d, b - d), color=BALL, width=0.9, layer=3)
    c.segment((x - 3.15, y - 3.1), (x - 3.15 + 3 * s, y - 3.1), color="ink", width=1.2)
    c.label((x - 3.15 + 1.5 * s, y - 3.08), r"3\ \mathrm{cm}", pos="above", gap=2, size="footnotesize", tick=True)
