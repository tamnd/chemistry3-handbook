"""M3, Chapter 10, the figures of the problems: a map of bases, a bridge, readings on a rod, a strip in two views, a slice of a rod."""

from _m3_10 import *

# name, W/(m K), millionths for a kelvin, colour
NINE = (("diamond", 2320, 1.0, CERAMIC), ("copper", 401, 16.7, METAL), ("aluminium", 237, 23.0, METAL), ("silicon", 149, 2.3, CERAMIC), ("carbon steel", 46, 13.2, METAL), ("alumina", 33, 4.6, CERAMIC),
        ("stainless steel", 14.3, 15.9, METAL), ("fused silica", 1.38, 0.52, CERAMIC), ("soda-lime glass", 1.0, 9.0, CERAMIC))


@figure("m3-10-problem-map-of-bases", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A map with the expansion in millionths for a kelvin from 0 to 25 and the thermal conductivity on powers of ten. Diamond 1.0 and 2320, copper 16.7 and 401, aluminium 23 and 237, silicon 2.3 and 149, carbon steel 13.2 and 46, alumina 4.6 and 33, stainless steel 15.9 and 14, fused silica 0.5 and 1.4, soda-lime glass 9 and 1. A dashed line stands at 10.")
def bases(c):
    page(c, FULL, 2.9)
    raw = plot(c, (1.5, 1.25, 12.8, 6.6), (0, 25), (-0.3, 3.6), (0, 5, 10, 15, 20, 25), (0, 1, 2, 3), "expansion in millionths for 1 K", "conductivity in W/(m K)", grid=True, ytick=lambda v: str(10**v))
    c.segment(raw(10, -0.3), raw(10, 3.6), color=WRONG, width=1.5, dash="dashed")
    for name, lam, a, colour in NINE:
        x, y = raw(a, math.log10(lam))
        dot(c, x, y, colour=colour, r=0.1)
        left = name in ("aluminium", "soda-lime glass")
        name = ["soda-lime", "glass"] if name == "soda-lime glass" else name
        words(c, x + (-0.18 if left else 0.18), y + 0.12, name, pos="left" if left else "right", gap=0, colour=colour)
    says(c, 13.35, 0.25, "measured")


@figure("m3-10-problem-bridge-in-summer", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A bridge of 60 metres from the side. Its left end is fixed on a pillar, its right end lies on a roller, and between the right end and the road there is a gap.")
def bridge(c):
    page(c, FULL, 1.75)
    earth = "#D6CFC4"
    c.polygon([(0.1, 0.3), (1.9, 0.3), (1.9, 1.75), (1.2, 1.75), (1.2, 2.75), (0.1, 2.75)], fill=earth, color=GREY, width=1.0)
    c.polygon([(13.35, 0.3), (11.2, 0.3), (11.2, 1.75), (12.1, 1.75), (12.1, 2.75), (13.35, 2.75)], fill=earth, color=GREY, width=1.0)
    rect(c, 1.25, 2.2, 11.75, 2.5, colour=METAL, fill=tint(METAL, 0.4))
    rect(c, 1.25, 2.5, 11.75, 2.75, colour=GREY, fill=tint(GREY, 0.75))
    c.polygon([(1.6, 2.2), (1.35, 1.75), (1.85, 1.75)], fill=METAL, color=METAL)
    c.circle((11.45, 1.975), 0.22, fill="#ffffff", color=METAL, width=1.4)
    c.path([(1.25, 3.2), (11.75, 3.2)], arrow="<->", color=GREY, width=1.0)
    words(c, 6.5, 3.5, "60 m")
    c.path([(12.5, 3.55), (11.95, 2.8)], arrow="->", color=WRONG, width=1.4)
    words(c, 12.6, 3.8, "gap", colour=WRONG)
    words(c, 1.0, 1.35, "fixed")
    words(c, 11.62, 1.35, "roller", pos="right", gap=0)
    words(c, 6.5, 1.85, "beams of steel, a road of concrete", colour="mutedtext")
    says(c, 10.9, 0.45, "drawn, the gap is much too wide")


@figure("m3-10-problem-readings-on-a-rod", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Five open rings for the temperature along a rod: 100 degrees at 0 millimetres, 68.5 at 40, 49.4 at 80, 37.9 at 120 and 30.8 at 160. The air has 20 degrees.")
def readings(c):
    page(c, FULL, 2.35)
    at = plot(c, (1.4, 1.25, 12.6, 5.1), (0, 170), (0, 100), (0, 20, 40, 60, 80, 100, 120, 140, 160), (0, 20, 40, 60, 80, 100), "way from the warm end in mm", "temperature in °C", grid=True)
    c.segment(at(0, 20), at(170, 20), color=COLD, width=1.3, dash="dashed")
    words(c, at(4, 0)[0], at(0, 11)[1], "air", pos="right", gap=0, colour=COLD)
    for x, t in ((0, 100), (40, 68.5), (80, 49.4), (120, 37.9), (160, 30.8)):
        assert abs(20 + 80 * math.exp(-x / 80) - t) < 0.06
        ring(c, *at(x, t), colour=METAL, r=0.12)
        words(c, at(x, t)[0] + 0.2, at(x, t)[1] + (0.22 if x else -0.1), f"{t:g}", pos="right", gap=0)
    says(c, 13.35, 0.25, "invented readings")


@figure("m3-10-problem-strip-two-views", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Left, a double strip held at its left end at 100 degrees; its free end stands above the straight line. Right, a straight line for the place of the end in millimetres against the temperature: 0 at 20 degrees and 3 at 100 degrees.")
def two(c):
    page(c, FULL, 2.5)
    words(c, 0.4, 5.75, "at 100 °C", pos="right", gap=0, colour="mutedtext")
    c.segment((0.95, 2.6), (5.9, 2.6), color=GREY, width=0.8, dash="dashed")
    end = bend(c, 0.95, 2.6, 4.7, 0.12, 0.13, ("#0F6868", "#B45309"))
    rect(c, 0.4, 2.05, 0.95, 3.15, colour=LINE, fill=tint(GREY, 0.5))
    words(c, 2.9, 3.55, "upper strip", colour="#0F6868")
    words(c, 3.6, 2.15, "lower strip", colour="#B45309")
    c.path([(5.85, 2.65), (5.85, end[1])], arrow="->", color=WRONG, width=1.5)
    words(c, 2.9, 0.75, ["the bow is drawn too large"], colour="mutedtext")
    at = plot(c, (7.6, 1.25, 12.7, 5.1), (0, 120), (-1, 4), (0, 20, 40, 60, 80, 100, 120), (-1, 0, 1, 2, 3, 4), "temperature in °C", "place of the end in mm", grid=True, ytick=lambda v: str(v).replace("-", "$-$"))
    slope = 1000 * 0.1**2 * 3 * 5e-6 / (4 * 0.5e-3) / 2
    assert abs(slope - 0.0375) < 1e-9
    line(c, at, [(0, -20 * slope), (120, 100 * slope)], colour=METAL, width=2.2)
    c.segment(at(0, 0), at(120, 0), color=GREY, width=1.0)
    says(c, 13.35, 0.2, "computed")


@figure("m3-10-problem-slice-of-a-rod", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="A rod with a slice between x and x plus dx. An arrow of heat enters the slice from the left, a smaller one leaves it at the right, and small arrows leave through its side into the air. The cross-section is A, the perimeter u.")
def piece(c):
    page(c, FULL, 1.9)
    y0, y1 = 1.55, 3.05
    rod(c, 0.6, 12.4, y0, y1, lambda s: 180 - 120 * s, edge=LINE)
    rect(c, 5.6, y0, 7.3, y1, colour="ink", fill="#ffffff", width=1.8)
    arrow(c, 3.9, 2.3, 5.5, 2.3, colour=WARM, width=4)
    arrow(c, 7.4, 2.3, 8.7, 2.3, colour=WARM, width=2.6)
    for x in (6.0, 6.45, 6.9):
        arrow(c, x, y1 + 0.05, x, y1 + 0.6, colour=WARM, width=1.6)
        arrow(c, x, y0 - 0.05, x, y0 - 0.55, colour=WARM, width=1.6)
    c.text((6.45, 2.3), "slice")
    words(c, 4.7, 3.45, "$\\Phi(x)$")
    words(c, 8.45, 3.45, "$\\Phi(x + \\mathrm{d}x)$")
    words(c, 6.45, 4.1, "to the air, through the side")
    c.text((5.6, 0.65), "$x$")
    c.text((7.45, 0.65), "$x + \\mathrm{d}x$")
    for x in (5.6, 7.3):
        c.segment((x, 0.9), (x, y0), color=GREY, width=0.9, dash="dashed")
    words(c, 10.9, 4.1, ["cross-section $A$,", "perimeter $u$"])
    words(c, 1.5, 3.45, "warm end", colour=WARM)
