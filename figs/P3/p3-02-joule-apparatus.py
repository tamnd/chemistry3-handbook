"""P3, Chapter 2, fig:acc-joule-apparatus. The machine of Joule, simplified from his description (joule1850)."""

from _p3 import GREY, STRUT, WORK, page, tint
from _p3_02 import BRASS, HOT, WATER, thermometer, weight

from chb.figlib import FULL, figure

W, H = FULL, 3.05


@figure("p3-02-joule-apparatus", size=(W, H), kind="drawing",
        alt="Two pieces of lead of 13 kilograms hang on strings on the left and on the right and sink by 1.6 metres. The strings run over two pulleys to a roller on an upright axle. The axle turns a wheel "
            "of brass paddles in a pot with 6.3 kilograms of water. Fixed vanes stand on the wall of the pot. A thermometer dips into the water.")
def machine(c):
    page(c, W, H)
    x, y = 6.73, 0.55
    c.polygon([(x - 1.75, y), (x + 1.75, y), (x + 1.75, y + 2.6), (x - 1.75, y + 2.6)], fill=tint(WATER, 0.75), color=None)
    c.path([(x - 1.75, y + 2.95), (x - 1.75, y), (x + 1.75, y), (x + 1.75, y + 2.95)], color=BRASS, width=2.4)
    c.segment((x - 1.75, y + 2.95), (x + 1.75, y + 2.95), color=BRASS, width=2.0)
    for z in (0.55, 1.35, 2.15):                       # the paddles turn between the fixed vanes
        c.polygon([(x - 1.05, y + z - 0.17), (x + 1.05, y + z - 0.17), (x + 1.05, y + z + 0.17), (x - 1.05, y + z + 0.17)], fill=tint(BRASS, 0.45), color=BRASS, width=0.9)
    for z in (0.95, 1.75):
        for s in (-1, 1):
            a, b = x + s * 1.72, x + s * 0.3
            c.polygon([(a, y + z - 0.08), (b, y + z - 0.08), (b, y + z + 0.08), (a, y + z + 0.08)], fill="white", color=GREY, width=0.8)
    c.segment((x, y + 0.15), (x, 6.0), color="ink", width=2.4)
    c.polygon([(x - 0.42, 4.75), (x + 0.42, 4.75), (x + 0.42, 5.85), (x - 0.42, 5.85)], fill=tint("#B7791F", 0.5), color="#B7791F", width=0.9)
    for k in range(5):
        c.segment((x - 0.42, 4.95 + 0.17 * k), (x + 0.42, 5.03 + 0.17 * k), color="ink", width=0.7)
    for s, z in ((-1, 5.5), (1, 5.05)):
        px = x + s * 4.1
        c.segment((x + s * 0.42, z), (px, z), color="ink", width=1.0)
        c.circle((px, z - 0.35), 0.35, color="ink", width=1.2, fill="white")
        c.circle((px, z - 0.35), 0.05, color="ink", fill="ink", n=12)
        c.segment((px + s * 0.35, z - 0.35), (px + s * 0.35, 3.2), color="ink", width=1.0)
        weight(c, px + s * 0.35, 2.45, 1.15, 0.75, "13 kg")
        c.arrow((px + s * 0.35, 2.3), (px + s * 0.35, 0.95), color=WORK, width=1.6)
        c.polygon([(px + s * 0.35 - 0.55, 0.62), (px + s * 0.35 + 0.55, 0.62), (px + s * 0.35 + 0.55, 0.55), (px + s * 0.35 - 0.55, 0.55)], fill=GREY, color=None)
    c.text((2.45, 1.6), STRUT + "it sinks", pos="right", gap=0, color=WORK)
    c.text((2.45, 1.15), STRUT + "by 1.6 m", pos="right", gap=0, color=WORK)
    thermometer(c, x + 1.35, y + 1.35, 2.9, 0.45, colour=HOT, r=0.12)
    c.text((x + 1.6, 4.05), STRUT + "thermometer", pos="right", gap=0)
    c.text((x - 0.6, 6.05), STRUT + "roller", pos="left", gap=0)
    c.path([(x - 0.62, 5.95), (x - 0.42, 5.75)], color="muted", width=0.6)
    c.text((x - 2.0, 4.3), STRUT + "string", pos="left", gap=0, color="mutedtext")
    c.path([(x - 2.5, 4.55), (x - 2.5, 5.45)], color="muted", width=0.6)
    c.text((8.85, 1.65), STRUT + "fixed vane", pos="right", gap=0, color="mutedtext")
    c.path([(8.8, 1.65), (8.3, 1.52)], color="muted", width=0.6)
    c.text((8.85, 1.1), STRUT + "paddle", pos="right", gap=0, color=BRASS)
    c.path([(8.8, 1.1), (7.6, 1.1)], color=BRASS, width=0.6)
    c.text((x, 0.22), STRUT + "6.3 kg of water", color=WATER)
