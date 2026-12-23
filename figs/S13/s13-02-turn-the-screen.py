"""S13, Chapter 2, fig:foi-turn. The places of the screen around the foil, with the count at each. The still twin of the
moving figure interactive/turn-the-screen."""

import math

from _s13 import page
from _s13_02 import BACKWAY, COUNT, GOLD, LEAD, PROTON

from chb.figlib import BACK, FULL, figure, tint

AT = sorted(COUNT)
assert AT == [15, 22.5, 30, 37.5, 45, 60, 75, 105, 120, 135, 150]
WORDS = {a: f"{n:,.0f}" if n >= 1e4 else f"{n:.0f}" if n >= 100 else f"{n:.1f}" for a, n in COUNT.items()}


@figure("s13-02-turn-the-screen", size=(FULL, 2.35), kind="drawing",
        alt="The experiment from above. A beam comes from the left and meets the foil. Eleven places of the screen lie on an arc "
            "over the foil, from 15 to 150 degrees, each with its count: 132,000 at 15 degrees, 27,300, 7800, 3300, 1435, 477 "
            "at 60, 211, 69.5 at 105, 51.9, 43.0 and 33.1 at 150 degrees, on the side where the beam comes from.")
def turn_the_screen(c):
    page(c, FULL, 2.35)
    x0, y0, r = 6.5, 0.85, 3.7
    c.polygon([(x0, 0.35), (12.6, 0.35), (12.6, 5.75), (x0, 5.75)], fill=tint(PROTON, 0.95), color=None, layer=BACK)
    c.polygon([(x0, 0.35), (0.4, 0.35), (0.4, 5.75), (x0, 5.75)], fill=tint(BACKWAY, 0.92), color=None, layer=BACK)
    c.polygon([(0.7, y0 - 0.35), (1.7, y0 - 0.35), (1.7, y0 + 0.35), (0.7, y0 + 0.35)], fill=tint(LEAD, 0.5), color=LEAD, width=0.8)
    c.arrow((1.7, y0), (12.4, y0), color=PROTON, width=1.3)
    c.segment((x0, y0 - 0.4), (x0, y0 + 0.75), color=GOLD, width=2.6)
    c.arc((x0, y0), r, 8, 158, color="muted", width=0.5, dash="dashed")
    for a in AT:
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        x, y, colour = x0 + r * u, y0 + r * v, BACKWAY if a > 90 else "ink"
        c.segment((x - 0.2 * v, y + 0.2 * u), (x + 0.2 * v, y - 0.2 * u), color="#4D7C0F", width=2.6)
        c.segment((x0 + 0.9 * u, y0 + 0.9 * v), (x - 0.12 * u, y - 0.12 * v), color=colour, width=0.5)
        c.text((x, y), WORDS[a], pos=a, gap=5, color=colour, size="")
        c.text((x0 + (r - 0.62) * u, y0 + (r - 0.62) * v), f"{a:g}°", pos="center", size="footnotesize", color="mutedtext", halo=True)
    c.text((0.55, 5.6), "came back", pos="below right", gap=2, color=BACKWAY)
    c.text((12.45, 5.6), "went through", pos="below left", gap=2)
    c.text((x0, y0 - 0.4), "gold foil", pos="below", gap=1)
