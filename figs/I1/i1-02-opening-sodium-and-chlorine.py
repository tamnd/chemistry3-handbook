"""I1, Chapter 2, fig:cyc-opening. Sodium burns in chlorine behind glass, and what is left in the vessel."""

import math
import random

from _i1_02 import page

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them

W, H = FULL, 2.55
GAS = "#C9D67A"


def vessel(c, x, y, gas):
    """A round vessel with a closed neck, 3 wide, that stands at (x, y)."""
    t = [math.radians(a) for a in range(-255, 76, 5)]
    r, cy = 1.55, y + 1.55
    body = [(x + r * math.cos(a), cy + r * math.sin(a)) for a in t]
    c.path([*body, (x + 0.4, cy + 2.1), (x - 0.4, cy + 2.1)], closed=True, fill=gas, color="ink", width=1.2)
    c.rounded_rect(x - 0.75, cy + 2.1, x + 0.75, cy + 2.22, 0.05, fill="#DCE6EE", width=0.8)
    c.path([(x - 0.75, y - 0.02), (x + 0.75, y - 0.02)], width=2.4, color="muted")


@figure("i1-02-opening-sodium-and-chlorine", size=(W, H), kind="drawing",
        alt="Two pictures of one closed round glass vessel in a hood, behind a sheet of glass. Left, a bright yellow light "
            "shines in a pale green gas. Right, the light is gone, a white crust covers the bottom and the wall of the "
            "vessel, and the gas above it is still pale green.")
def opening(c):
    page(c, W, H)
    for k, words in enumerate(("while it burns", "afterwards")):
        x0 = 0.15 + 6.75 * k
        c.polygon([(x0, 0.75), (x0 + 6.4, 0.75), (x0 + 6.4, 6.35), (x0, 6.35)], fill="#EEF1F4" if k else "#E2E5EA", width=1.4)
        c.polygon([(x0, 0.75), (x0 + 6.4, 0.75), (x0 + 6.4, 1.05), (x0, 1.05)], fill="#C6CBD1", width=0.8)
        x, y = x0 + 3.2, 1.35
        if k == 0:
            for r, pale in ((2.55, 0.78), (2.2, 0.6)):
                ring = [(x + r * math.cos(math.radians(a)), y + 1.6 + r * math.sin(math.radians(a))) for a in range(0, 360, 3)]
                c.polygon([(u, max(v, 1.05)) for u, v in ring], fill=tint("#FFE14A", pale), color="none", width=0)
        vessel(c, x, y, "#F6E784" if k == 0 else tint(GAS, 0.35))
        if k == 0:
            for a in range(0, 360, 30):
                u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
                c.segment((x + 0.62 * u, y + 1.0 + 0.62 * v), (x + 0.95 * u, y + 1.0 + 0.95 * v), color="#C98A00", width=1.3)
            c.circle((x, y + 1.0), 0.48, fill="#FFF7B8", color="#C98A00", width=1.0)
        else:
            t = [math.radians(a) for a in range(-160, -19, 5)]
            rim = [(x + 1.5 * math.cos(a), y + 1.55 + 1.5 * math.sin(a)) for a in t]
            top = [(px, y + 0.42 + 0.9 * ((px - x) / 1.45) ** 2 * 0.72) for px, _ in reversed(rim)]
            c.path([*rim, *top], closed=True, fill="white", color="ink", width=0.8)
            rng = random.Random(3)
            for _ in range(26):
                a = math.radians(rng.uniform(-150, -30))
                r = rng.uniform(1.15, 1.42)
                px, py = x + r * math.cos(a), y + 1.55 + r * math.sin(a)
                s = rng.uniform(0.04, 0.07)
                c.polygon([(px - s, py - s), (px + s, py - s), (px + s, py + s), (px - s, py + s)], fill="#DDE3E8", color="muted", width=0.4)
            c.text((x + 1.75, y + 2.5), "green gas", pos="right", gap=0, size="footnotesize")
            c.segment((x + 0.7, y + 2.3), (x + 1.75, y + 2.5), width=0.5)
            c.text((x + 1.75, y + 0.35), "white salt", pos="right", gap=0, size="footnotesize")
            c.segment((x + 0.9, y + 0.5), (x + 1.75, y + 0.35), width=0.5)
        for dx in (0.45, 0.7, 0.95):                     # light on the glass sheet in front
            c.segment((x0 + dx, 5.1 - 0.6 * dx), (x0 + dx + 0.7, 6.1 - 0.6 * dx), color="white", width=1.8)
        c.text((x0 + 3.2, 0.36), words)
