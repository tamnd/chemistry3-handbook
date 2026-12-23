"""P3, Chapter 2, fig:acc-rising-air. Dry air over a mountain of 2 km, 9.7 K for each kilometre."""

from _p3 import GREY, STRUT, WORK, page, tint
from _p3_02 import COOL, HOT, STEEL

from chb.figlib import FULL, figure

W, H = FULL, 2.75
LAPSE = 0.02896 * 9.81 / 29.2 * 1000
assert round(LAPSE, 1) == 9.7
AT = [20.0 - LAPSE * km for km in (0, 1, 2)]
assert [f"{t:.1f}" for t in AT] == ["20.0", "10.3", "0.5"]


@figure("p3-02-rising-air", size=(W, H), kind="drawing",
        alt="A mountain of 2 kilometres. A round piece of air starts at the left foot with 20.0 degrees Celsius. At 1 kilometre it is larger and has 10.3 degrees, and at the top it is larger still and has 0.5 degrees. On the right side it "
            "comes down, gets smaller and has 10.3 and then 20.0 degrees again.")
def rising(c):
    page(c, W, H)
    foot, km = 0.75, 2.1
    c.polygon([(3.2, foot), (4.3, 1.9), (5.0, 2.75), (5.9, 4.2), (6.35, 4.75), (6.75, foot + 2 * km), (7.15, 4.7), (7.7, 4.0), (8.5, 2.7), (9.2, 1.8), (10.3, foot)], fill=tint(STEEL, 0.72), color=STEEL, width=1.0)
    for k in (0, 1, 2):
        c.segment((1.0, foot + k * km), (12.9, foot + k * km), color="light" if k else STEEL, width=0.7 if k else 1.2, layer=0)
        c.text((0.9, foot + k * km), STRUT + f"{k} km", pos="left", gap=0, color="mutedtext")
    for x, k, r, colour in ((2.3, 0, 0.42, HOT), (3.55, 1, 0.52, WORK), (6.75, 2, 0.62, COOL), (9.95, 1, 0.52, WORK), (11.2, 0, 0.42, HOT)):
        y = foot + k * km + r + 0.08
        c.circle((x, y), r, color=colour, width=1.2, fill=tint(colour, 0.8))
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            out = 0.86 if k else 0.8
            if 0 < x - 1 < 5:
                c.arrow((x + a * r * 0.35, y + b * r * 0.35), (x + a * r * out, y + b * r * out), color=colour, width=0.8)
            elif x > 8:
                c.arrow((x + a * r * out, y + b * r * out), (x + a * r * 0.35, y + b * r * 0.35), color=colour, width=0.8)
        words = STRUT + f"{AT[k]:.1f} °C"
        side = {2.3: "left", 3.55: "left", 6.75: "right", 9.95: "right", 11.2: "right"}[x]
        c.text((x + (-r - 0.1 if side == "left" else r + 0.1), y), words, pos=side, gap=0, color=colour)
    for p, q in (((2.55, 1.95), (3.1, 2.75)), ((4.05, 3.95), (5.9, 5.35)), ((7.7, 5.0), (9.4, 3.95)), ((10.4, 2.75), (10.95, 1.95))):
        c.arrow(p, q, color=GREY, width=1.3)
    c.text((2.6, 0.35), STRUT + "it pushes and gets colder", color="mutedtext")
    c.text((10.9, 0.35), STRUT + "it is pushed and gets warmer", color="mutedtext")
