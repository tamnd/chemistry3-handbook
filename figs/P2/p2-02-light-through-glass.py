"""P2, Chapter 2, fig:sol-light-through-glass. Four equal layers of blue liquid, each of which lets half of the red light
through. Below, the same as absorbance."""

import math

from _p2_02 import DYE, MARK, tint

from chb.figlib import BACK, FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

RED = "#C62828"
W, GAP, H = 2.0, 1.7, 3.6
LEFT = [0.5 ** k for k in range(5)]


@figure("p2-02-light-through-glass", size=(FULL, 2.9), kind="drawing",
        alt="A beam of red light goes through four equal glasses of blue liquid. Its height is halved in each: 100, 50, 25, "
            "12.5 and 6.25 percent. Below, a row of bars shows the absorbance after each glass: 0, 0.30, 0.60, 0.90 and "
            "1.20, equal steps.")
def light_through_glass(c):
    for k, part in enumerate(LEFT):
        x = k * (W + GAP)
        low, high = H / 2 - 1.45 * part, H / 2 + 1.45 * part
        c.path([(x, low), (x + GAP, low), (x + GAP, high), (x, high)], closed=True, color=None, width=0, fill=tint(RED, 0.25))
        c.text((x + GAP / 2, H + 0.45), f"{100 * part:g}%".replace("%", "\\%"), color=RED)
        if k < 4:
            g = x + GAP
            nxt = 1.45 * LEFT[k + 1]
            c.path([(g, 0), (g + W, 0), (g + W, H), (g, H)], closed=True, color="ink", width=1.0, layer=BACK, fill=tint(DYE, 0.72))
            # inside the glass the beam falls by the same rule, drawn in steps of a twentieth
            top = [(g + W * i / 20, H / 2 + 1.45 * part * 0.5 ** (i / 20)) for i in range(21)]
            c.path([*top, *[(x_, H - y_) for x_, y_ in reversed(top)]], closed=True, color=None, width=0, fill=tint(RED, 0.4))
            assert abs(top[-1][1] - H / 2 - nxt) < 1e-9
        a = -math.log10(part)
        base = -3.5
        if a:
            c.path([(x + 0.45, base), (x + GAP - 0.45, base), (x + GAP - 0.45, base + 1.9 * a), (x + 0.45, base + 1.9 * a)], closed=True,
                   width=0.5, fill=tint(MARK, 0.35))
        c.text((x + GAP / 2, base - 0.5), f"{a:.2f}" if a else "0")
    c.segment((0, -3.5), (4 * (W + GAP) + GAP, -3.5), width=0.8)
    c.text((-0.3, H / 2), "red light", pos="left", gap=0)
    c.text((-0.3, -3.5 + 0.35), "absorbance", pos="left", gap=0)
