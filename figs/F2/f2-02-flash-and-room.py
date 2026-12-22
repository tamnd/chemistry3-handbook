"""F2, Chapter 2, fig:lbl-flash-and-room. The air over five liquids, as a multiple of the lower limit, against the temperature.

The lines go through the vapour pressure at 20 °C and normal pressure at the boiling point, with ln p linear in 1/T."""

import math

from _f2_label import MARK

from chb.figlib import FULL, figure

DATA = {  # name: kPa at 20 °C, boiling point, lower limit in percent, measured flash point (PubChem 8058, 180, 8857, 702, 176)
    "hexane": (17, 69, 1.1, -22), "acetone": (24, 56, 2.5, -18), "ethyl acetate": (10, 77, 2.2, -4), "ethanol": (5.8, 78, 3.3, 12),
    "acetic acid": (1.5, 118, 4.0, 39)}
COLOUR = {"hexane": "#7A3E9D", "acetone": "#B3471B", "ethyl acetate": "#8A6A00", "ethanol": "#0F766E", "acetic acid": "#334155"}


def times(name, t):
    p, boil, low, _ = DATA[name]
    x, x0, x1 = (1 / (s + 273.15) for s in (t, 20, boil))
    return p * math.exp((x - x0) / (x1 - x0) * math.log(101.325 / p)) / 1.01325 / low


@figure("f2-02-flash-and-room", size=(FULL, 3.3), kind="graph",
        alt="Five rising curves over the temperature from \u221240 to 60 °C. The height is the share of vapour divided by the lower limit, on a scale from "
            "0.1 to 100. At 20 °C hexane is at 15, acetone at 9.5, ethyl acetate at 4.5, ethanol at 1.7 and acetic acid at 0.37. The measured flash "
            "points are rings at the height 1, close to where the curves cross it.")
def flash_room(c):
    c.view(0, 13.4, 0, 8.35)
    x0, x1, y0, y1 = 1.5, 11.3, 1.2, 7.7

    def q(t, v):
        return x0 + (t + 40) / 100 * (x1 - x0), y0 + (math.log10(v) + 1) / 3 * (y1 - y0)
    c.path([(x0, q(0, 1)[1]), (x1, q(0, 1)[1]), (x1, y1), (x0, y1)], closed=True, fill="#FBEDE4", color=None)
    for v in (0.1, 1, 10, 100):
        c.segment(q(-40, v), q(60, v), color="light" if v != 1 else "ink", width=0.5 if v != 1 else 1.0)
        c.text((x0 - 0.2, q(0, v)[1]), f"{v:g}", pos="left", size="small", gap=0)
    for t in range(-40, 61, 20):
        c.segment(q(t, 0.1), q(t, 100), color="light", width=0.5)
        c.text((q(t, 1)[0], y0 - 0.35), f"\u2212{-t}" if t < 0 else str(t), size="small", gap=0)
    c.text(((x0 + x1) / 2, 0.3), "temperature of the liquid and the air, °C", gap=0)
    c.text((x0 - 0.9, 8.1), "vapour, in multiples of the lower limit", pos="right", gap=0)
    c.segment(q(20, 0.1), q(20, 100), color=MARK, width=1.6)
    c.text((q(20, 1)[0] + 0.12, y0 + 0.3), "a room", pos="right", color=MARK, size="small", gap=0)
    c.text((x0 + 0.15, y1 - 0.35), "enough vapour", pos="right", size="small", color="#B3471B", gap=0)
    c.text((q(44, 1)[0], q(0, 1)[1] - 0.4), "too little", pos="right", size="small", color="muted", gap=0)
    for name in DATA:
        pts = [(t, times(name, t)) for t in [-40 + 0.5 * k for k in range(201)]]
        c.path([q(t, v) for t, v in pts if 0.1 <= v <= 100], color=COLOUR[name], width=1.5)
        c.text((x1 + 0.15, q(60, times(name, 60))[1]), name, pos="right", color=COLOUR[name], size="small", gap=0)
    for name, (*_, flash) in DATA.items():
        c.circle(q(flash, 1), 0.15, fill="white", color=COLOUR[name], width=1.6)
