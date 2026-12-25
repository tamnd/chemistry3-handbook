"""P5, Chapter 12, fig:ftr-inside. The machine from above."""

import math

from _p5 import GLASS, tube
from _p5_10 import FULL, GREY, INK, W, figure, page, rect, say, says, tint

H = 3.5
WARM, A, B = "#B45309", "#1D4ED8", "#0F766E"


@figure("p5-12-half-silver-plate", size=(FULL, H), kind="apparatus",
        alt="The machine from above. A glowing rod on the left sends light to a plate that stands at a slant in the middle. One half goes up to a mirror that stands still and comes back, the other goes on to the right to a mirror that can move and comes back. Together they go down through a tube with gas to the detector.")
def draw(c):
    page(c, FULL, H)
    x, y = 5.6, 4.9
    rect(c, 0.5, y - 0.75, 0.85, y + 0.75, WARM, tint(WARM, 0.5), 1.2)
    say(c, 0.3, y - 1.2, "glowing rod", pos="right", color=WARM)
    c.arrow((1.0, y), (x - 0.25, y), color=WARM, width=2.6)
    c.segment((x - 0.75, y - 0.75), (x + 0.75, y + 0.75), color=GLASS, width=3.2)
    say(c, x - 0.95, y - 0.75, ["plate that splits", "the light"], pos="left", color=GLASS)
    for s, ink in ((-0.13, A), (0.13, A)):
        p, q = (x + s, y + 0.35), (x + s, 7.85)
        c.arrow(*((p, q) if s < 0 else (q, p)), color=ink, width=1.6)
    for s, ink in ((-0.13, B), (0.13, B)):
        p, q = (x + 0.45, y + s), (10.2, y + s)
        c.arrow(*((p, q) if s < 0 else (q, p)), color=ink, width=1.6)
    rect(c, x - 0.95, 7.95, x + 0.95, 8.15, GREY, "#9CA3AF", 0.8)
    say(c, x + 1.15, 8.05, "mirror that stands still", pos="right", color=A)
    rect(c, 10.3, y - 0.95, 10.5, y + 0.95, GREY, "#9CA3AF", 0.8)
    rect(c, 11.3, y - 0.95, 11.5, y + 0.95, GREY, "white", 0.8, dash="dashed")
    c.arrow((10.5, y + 1.3), (11.5, y + 1.3), color=INK, width=1.2, both=True)
    say(c, 11.0, y + 1.65, "$d$")
    say(c, 9.0, y - 1.35, ["mirror that moves:", "the light has $\\delta = 2d$ more to go"], color=B)
    c.arrow((x - 0.13, y - 0.35), (x - 0.13, 3.35), color=A, width=1.6)
    c.arrow((x + 0.13, y - 0.35), (x + 0.13, 3.35), color=B, width=1.6)
    tube(c, x - 0.55, 1.75, x + 0.55, 3.25, 9, seed=4)
    say(c, x + 0.8, 2.5, "gas", pos="right")
    c.arrow((x, 1.65), (x, 1.15), color=WARM, width=2.2)
    c.path([(x - 0.5, 1.05), *[(x - 0.5 * math.cos(math.pi * k / 20), 1.05 - 0.5 * math.sin(math.pi * k / 20)) for k in range(21)]],
           closed=True, color=INK, width=1.2, fill="#E5E7EB")
    say(c, x + 0.8, 0.85, "detector: the light of all colours together", pos="right")
    says(c, W - 0.3, 0.3, "drawn, not to scale")
