"""M3, Chapter 10, Sections 2 and 9: two carriers of heat, what stops a wave, twelve solids, the handle, the base of a chip, and two blocks of one temperature."""

import random

from _m3_10 import *

HANDLES = (("copper", 401, COPPER), ("aluminium", 237, METAL), ("carbon steel", 45.8, "#1F2937"), ("stainless steel", 16.3, PULL), ("wood", 0.16, POLYMER))


def atoms(c, x0, y0, cols, rows, s, push=lambda i, j: (0, 0), r=0.17, colour=METAL, odd=None):
    """Balls on a square net with bonds between them; push moves one, odd = {(i, j): (r, colour)} makes one different."""
    at = {(i, j): (x0 + s * i + push(i, j)[0], y0 + s * j + push(i, j)[1]) for i in range(cols) for j in range(rows)}
    for (i, j), p in at.items():
        for q in ((i + 1, j), (i, j + 1)):
            if q in at:
                c.segment(p, at[q], color=STEEL, width=1.0, layer=FILL)
    for key, p in at.items():
        rr, col = (odd or {}).get(key, (r, colour))
        c.circle(p, rr, fill=tint(col, 0.55), color=col, width=0.9)
    return at


@figure("m3-10-two-carriers", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Two panels, each with a warm side at the left and a cold side at the right. Left, a metal: ions in rows and small electrons between them with arrows that point mostly to the right. Right, a crystal without free electrons: atoms joined by lines, some pressed together and some pulled apart, as in a wave that runs to the right.")
def carriers(c):
    page(c, FULL, 2.3)
    for x, t, col in ((0.1, "electrons", METAL), (6.8, "vibrations", CERAMIC)):
        panel(c, x, 0.1, x + 6.5, 5.05, colour=col)
        words(c, x + 3.25, 5.4, r"\textbf{" + t + "}")
        rect(c, x + 0.25, 0.85, x + 0.45, 4.0, colour=WARM, fill=heat(180))
        rect(c, x + 6.05, 0.85, x + 6.25, 4.0, colour=COLD, fill=heat(20))
        words(c, x + 0.25, 4.45, "warm", pos="right", gap=0, colour=WARM)
        words(c, x + 6.25, 4.45, "cold", pos="left", gap=0, colour=COLD)
    for i in range(6):
        for j in range(4):
            c.circle((0.98 + 0.93 * i, 1.0 + 0.93 * j), 0.24, fill=tint(METAL, 0.72), color=METAL, width=0.8)
            words(c, 0.98 + 0.93 * i, 1.0 + 0.93 * j, "+", colour="mutedtext")
    for x, y, d in ((1.44, 1.5, 0.75), (2.35, 3.3, 0.7), (3.3, 1.45, 0.6), (3.75, 2.4, 0.55), (1.45, 2.42, 0.7), (4.65, 3.35, 0.45), (4.7, 1.5, 0.45), (5.45, 2.42, -0.4)):
        electron(c, x, y)
        c.path([(x + (0.17 if d > 0 else -0.17), y), (x + d + (0.17 if d > 0 else -0.17), y)], arrow="->", color=PULL, width=1.4, layer=MARK)
    words(c, 3.35, 0.45, "each takes its energy along", colour="mutedtext")
    atoms(c, 7.55, 1.0, 11, 4, 0.52, push=lambda i, j: (0.15 * math.sin(2 * math.pi * i / 5.5), 0.33 * j + 0.0), r=0.14, colour=CERAMIC)
    words(c, 10.05, 0.45, "each atom pulls its neighbour", colour="mutedtext")
    c.path([(8.9, 4.3), (11.3, 4.3)], arrow="->", color=CERAMIC, width=2.0)


@figure("m3-10-what-stops-a-vibration", size=(FULL, 2.0), aspect="auto", kind="particles",
        alt="Four panels with an arrow that enters from the left. Perfect crystal: the arrow goes through. One heavy foreign atom: the arrow breaks up there. Border between two grains, where the rows turn: the arrow ends at the border. Glass, with atoms in no order: the arrow ends after one step.")
def stops(c):
    page(c, FULL, 2.0)
    w = 3.3
    for k, (t, u) in enumerate((("perfect crystal", "goes through"), ("foreign atom", "is scattered"), ("border of grains", "stops there"), ("glass", "a fault at each step"))):
        x = 0.08 + k * (w + 0.03)
        panel(c, x, 0.72, x + w - 0.08, 4.45, colour=CERAMIC)
        words(c, x + w / 2 - 0.04, 4.78, t)
        words(c, x + w / 2 - 0.04, 0.35, u, colour="mutedtext")
        s, x0, y0, end = 0.5, x + 0.36, 1.12, 0
        if k < 2:
            atoms(c, x0, y0, 6, 7, s, r=0.12, colour=CERAMIC, odd={(3, 3): (0.24, "#1F2937")} if k else None)
            end = x + w - 0.2 if not k else x0 + 3 * s - 0.3
        elif k == 2:
            atoms(c, x0, y0, 3, 7, s, r=0.12, colour=CERAMIC)
            a = math.radians(27)
            for i in range(-2, 9):
                for j in range(-6, 9):
                    p, q = x + 1.95 + s * (i * math.cos(a) - j * math.sin(a)), y0 + s * (i * math.sin(a) + j * math.cos(a))
                    if x + 1.75 < p < x + w - 0.3 and 0.98 < q < 4.25:
                        c.circle((p, q), 0.12, fill=tint(CERAMIC, 0.55), color=CERAMIC, width=0.9)
            c.path(soft([(x + 1.55, 0.85), (x + 1.63, 2.0), (x + 1.5, 3.2), (x + 1.6, 4.35)]), color=GREY, width=1.4, dash="dashed")
            end = x + 1.5
        else:
            rnd, done = random.Random(4), []
            while len(done) < 38:
                p, q = x + 0.3 + 2.6 * rnd.random(), 1.02 + 3.1 * rnd.random()
                if all((p - a) ** 2 + (q - b) ** 2 > 0.135 for a, b in done):
                    done.append((p, q))
                    c.circle((p, q), 0.12, fill=tint(CERAMIC, 0.55), color=CERAMIC, width=0.9)
            end = x + 0.72
        y = y0 + 3 * s
        arrow(c, x + 0.02, y, end, y, colour=WARM, width=2.4)
        if k == 1:
            for b in (55, -55, 125):
                c.path([(x0 + 3 * s + 0.3 * math.cos(math.radians(b)), y + 0.3 * math.sin(math.radians(b))), (x0 + 3 * s + 0.95 * math.cos(math.radians(b)), y + 0.95 * math.sin(math.radians(b)))],
                       arrow="->", color=WARM, width=1.2, layer=MARK)


@figure("m3-10-ladder-of-conductors", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Twelve solids on a line of powers of ten for the thermal conductivity in watts for a metre and a kelvin: diamond 2320, silver 429, copper 401, aluminium nitride 272, aluminium 237, silicon 149, carbon steel 46, alumina 33, stainless steel 14, fused silica 1.4, soda-lime glass 0.7 to 1.3, acrylic glass about 0.2. Metals and ceramics are mixed.")
def ladder(c):
    page(c, FULL, 2.95)
    x0, x1, top, step = 3.7, 11.4, 7.1, 0.46
    rows = (("diamond", 2320, 2320, CERAMIC, "ceramic"), ("silver", 429, 429, METAL, "metal"), ("copper", 401, 401, METAL, "metal"), ("aluminium nitride", 272, 272, CERAMIC, "ceramic"),
            ("aluminium", 237, 237, METAL, "metal"), ("silicon", 149, 149, CERAMIC, "semiconductor"), ("carbon steel", 46, 46, METAL, "metal"), ("alumina", 33, 33, CERAMIC, "ceramic"),
            ("stainless steel", 14.3, 14.3, METAL, "metal"), ("fused silica", 1.38, 1.38, CERAMIC, "glass"), ("soda-lime glass", 0.7, 1.3, CERAMIC, "glass"), ("acrylic glass", 0.17, 0.20, POLYMER, "polymer"))

    def at(v):
        return x0 + (x1 - x0) * (math.log10(v) + 1) / 4.5

    y1 = top - step * 11 - 0.35
    for p in range(-1, 4):
        c.segment((at(10**p), y1), (at(10**p), top + 0.25), color="light", width=0.7, layer=BACK)
        words(c, at(10**p), y1 - 0.3, f"{10**p:g}")
    c.path([(x0, y1), (x1 + 0.1, y1)], arrow="->", width=1.0)
    words(c, 6.6, y1 - 0.78, "thermal conductivity in W/(m K)", colour="mutedtext")
    for k, (name, lo, hi, colour, group) in enumerate(rows):
        y = top - step * k
        words(c, x0 - 0.2, y, name, pos="left", gap=0)
        if hi > lo:
            c.segment((at(lo), y), (at(hi), y), color=colour, width=5)
        dot(c, at(math.sqrt(lo * hi)), y, colour=colour, r=0.11)
        words(c, 13.35, y, group, pos="left", gap=0, colour=colour)
    says(c, 13.35, 0.3, "measured, near room temperature")


@figure("m3-10-handle-along-its-length", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Temperature in degrees Celsius against the way from the pan, from 0 to 150 millimetres, for five handles that begin at 180. Copper ends at 156, aluminium at 143, carbon steel at 76, stainless steel at 38. Wood falls to 20 within the first 30 millimetres. A line at 43 is the limit for a hand, and stainless steel crosses it at 112 millimetres.")
def along(c):
    page(c, FULL, 2.75)
    at = plot(c, (1.3, 1.25, 10.2, 6.15), (0, 150), (0, 180), (0, 50, 100, 150), (0, 60, 120, 180), "way from the pan in mm", "temperature in °C")
    c.segment(at(0, 43), at(150, 43), color=WRONG, width=1.2, dash="dashed")
    words(c, at(25, 43)[0], at(0, 43)[1] - 0.27, "limit for a hand, 43 °C", colour=WRONG, pos="right")
    for name, lam, colour in HANDLES:
        curve(c, at, lambda x, lam=lam: handle(x, lam), 0, 150, colour=colour, width=2.0, n=200)
        end = handle(150, lam)
        words(c, at(150, 0)[0] + 0.2, at(0, end)[1] - (0.08 if lam < 1 else 0), f"{name}, {end:.0f} °C", pos="right", gap=0, colour=colour)
    assert 111 < root(lambda x: handle(x, 16.3) - 43, 1, 149) < 112.5
    says(c, 13.35, 0.25, "computed")


@figure("m3-10-chip-and-base", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Left, a chip of one square centimetre on a plate of one millimetre, with 10 watts going down through it. Right, bars for the drop of temperature in the plate: diamond 0.04 kelvin, copper 0.25, aluminium nitride 0.37, aluminium 0.42, silicon 0.67, alumina 3.0. The bars of copper, aluminium and silicon are open because they conduct a current.")
def chip(c):
    page(c, FULL, 2.3)
    rect(c, 0.5, 2.1, 4.0, 2.75, colour=CERAMIC, fill=tint(CERAMIC, 0.7))
    rect(c, 1.25, 2.75, 3.25, 3.2, colour="ink", fill="#4B5563")
    c.text((2.25, 2.975), STRUT + "chip", color="#ffffff", pos="center")
    words(c, 0.62, 2.42, "plate", pos="right", gap=0)
    for x in (1.75, 2.25, 2.75):
        arrow(c, x, 2.62, x, 1.35, colour=WARM, width=1.8)
    words(c, 2.25, 0.95, "10 W through 1 cm²")
    words(c, 2.25, 4.0, ["a plate of 1 mm", "between chip and cooler"], colour="mutedtext")
    x0, x1 = 7.0, 12.2
    for k, (name, lam, current) in enumerate((("diamond", 2320, False), ("copper", 401, True), ("aluminium nitride", 272, False), ("aluminium", 237, True), ("silicon", 149, True), ("alumina", 33, False))):
        y, v = 5.0 - 0.62 * k, 1e5 * 1e-3 / lam
        colour = METAL if name in ("copper", "aluminium") else CERAMIC
        rect(c, x0, y - 0.2, x0 + (x1 - x0) * v / 3.1, y + 0.2, colour=colour, fill="#ffffff" if current else tint(colour, 0.45), width=1.3)
        words(c, x0 - 0.15, y, name, pos="left", gap=0)
        words(c, x0 + (x1 - x0) * v / 3.1 + 0.12, y, f"{v:.2f} K" if v < 1 else f"{v:.1f} K", pos="right", gap=0)
    c.segment((x0, 1.55), (x0, 5.35), width=1.0)
    rect(c, 7.1, 0.95, 7.5, 1.2, colour=METAL, fill="#ffffff", width=1.3)
    words(c, 7.65, 1.07, "open: conducts a current too", pos="right", gap=0, colour="mutedtext")
    says(c, 13.35, 0.35, "computed drop in the plate")


@figure("m3-10-check-which-handle", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three curves of the temperature along a handle of 150 millimetres, with no names of solids. A falls from 180 to 143 degrees. B falls to 80 at 52 millimetres and ends at 38. C falls to 20 within 60 millimetres.")
def which(c):
    page(c, FULL, 2.3)
    at = plot(c, (1.3, 1.25, 11.6, 5.0), (0, 150), (0, 180), (0, 25, 50, 75, 100, 125, 150), (0, 20, 40, 60, 80, 100, 120, 140, 160, 180), "way from the pan in mm", "temperature in °C", grid=True, ytick=lambda v: str(v) if v % 40 == 20 else "")
    for name, lam, colour, x, dy in (("A", 237, METAL, 80, 0.3), ("B", 16.3, PULL, 80, 0.32), ("C", 1.2, CERAMIC, 17, -0.05)):
        curve(c, at, lambda x, lam=lam: handle(x, lam), 0, 150, colour=colour, width=2.0, n=200)
        p = at(x, handle(x, lam))
        words(c, p[0] + (0.25 if name == "C" else 0), p[1] + dy, r"\textbf{" + name + "}", colour=colour)
    says(c, 13.35, 0.25, "computed")


@figure("m3-10-error-metal-is-cold", size=(FULL, 2.0), aspect="auto", kind="story",
        alt="A block of metal and a block of wood, each with a thermometer that shows 20 degrees. A finger touches each one. From the finger on metal many arrows of heat go into the block, from the finger on wood only one short arrow.")
def error(c):
    page(c, FULL, 2.0)
    for x, name, colour, fill, n in ((0.5, "metal", METAL, tint(METAL, 0.55), 5), (7.2, "wood", "#8A5A2B", "#E5C9A0", 1)):
        rect(c, x, 0.75, x + 5.6, 2.35, colour=colour, fill=fill, width=1.3, layer=BACK)
        words(c, x + 1.0, 1.1, name)
        thermometer(c, x + 1.0, 2.15, 0.35, "20 °C", tall=1.8)
        fx = x + 3.7
        c.path([(fx - 0.36, 4.75), (fx - 0.34, 2.75), (fx - 0.2, 2.42), (fx, 2.36), (fx + 0.2, 2.42), (fx + 0.34, 2.75), (fx + 0.36, 4.75)], color=SKINLINE, width=1.2, fill=SKIN)
        words(c, fx + 0.55, 3.9, "33 °C", pos="right", gap=0)
        for k in range(n):
            a = math.radians(-90 + (k - (n - 1) / 2) * 34)
            d = 1.3 if n > 1 else 0.55
            arrow(c, fx + 0.12 * math.cos(a), 2.3 + 0.12 * math.sin(a), fx + d * math.cos(a), 2.3 + d * math.sin(a) * (0.98 if n > 1 else 1), colour=WARM, width=2.0)
    words(c, 4.2, 0.4, "much heat leaves the finger", colour="mutedtext")
    words(c, 10.9, 0.4, "little heat leaves the finger", colour="mutedtext")
