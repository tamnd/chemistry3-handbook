"""I1, Chapter 5, Section 3: the solvated electron, its hole, its band, and the way from blue to bronze."""

import math
from itertools import pairwise

import numpy as np
from _i1_05 import (
    BLUE,
    BRONZE,
    FINE,
    GOLD,
    MARK,
    PULL,
    PUSH,
    STRUT,
    WRONG,
    D,
    ammonia,
    card,
    cloud,
    cross,
    flask,
    ion,
    page,
    tick,
    tint,
)
from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them


def light(nm):
    """A colour of the page for light of a wavelength, only for the eye."""
    stops = [(400, (70, 0, 110)), (440, (30, 40, 220)), (490, (0, 170, 220)), (530, (30, 180, 40)), (575, (235, 215, 20)),
             (600, (245, 140, 10)), (630, (230, 30, 20)), (700, (150, 0, 10)), (760, (40, 0, 5))]
    nm = min(max(nm, 400), 759.9)
    a, p, b, q = next((a, p, b, q) for (a, p), (b, q) in pairwise(stops) if nm < b)
    t = (nm - a) / (b - a)
    return "#" + "".join(f"{round(u + t * (v - u)):02X}" for u, v in zip(p, q, strict=True))


def rainbow(c, x, y0, y1, first=400, last=750, n=60):
    """The colours that the eye sees between two heights. x turns nanometres into a place on the page."""
    for i in range(n):
        a, b = first + (last - first) * i / n, first + (last - first) * (i + 1) / n
        u, v = sorted((x(a), x(b)))
        c.polygon([(u, y0), (v + 0.015, y0), (v + 0.015, y1), (u, y1)], fill=light((a + b) / 2), color="none", width=0)


@figure("i1-05-three-views-blue", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of sodium in ammonia. What you see: a closed glass vessel with a deep blue liquid. What the particles do: a "
            "sodium ion among ammonia molecules whose nitrogen points to it, and a blue cloud, the electron, among ammonia "
            "molecules whose hydrogen points to it. What the symbols say: Na becomes Na plus and e minus, both in ammonia.")
def three_views_blue(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    see.polygon([(2.3, 0.8), (7.7, 0.8), (7.7, 5.2), (2.3, 5.2)], fill=BLUE, color="none", width=0)
    see.path([(2.3, 5.9), (2.3, 0.8), (7.7, 0.8), (7.7, 5.9), (6.0, 7.1), (6.0, 7.7), (4.0, 7.7), (4.0, 7.1)], closed=True, width=1.3)
    see.polygon([(3.8, 7.6), (6.2, 7.6), (6.2, 8.5), (3.8, 8.5)], fill="#6B7280", width=1.0)
    see.segment((2.75, 1.6), (2.75, 4.6), color="white", width=1.6)
    for x, y, r, n, inward in ((2.7, 6.4, 1.62, 5, False), (6.7, 3.2, 2.15, 7, True)):
        for i in range(n):
            a = 360 * i / n + 12
            ammonia(do, x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)), a + 180, r=0.55, inward=inward)
    ion(do, 2.7, 6.4, "Na", 0.85, size="scriptsize")
    cloud(do, 6.7, 3.2, 1.35)
    do.text((7.2, 7.5), "electron", size=FINE, color=BLUE)
    do.arrow((7.2, 7.0), (6.85, 4.7), width=0.8)
    symbols.label((5, 7.3), r"\mathrm{Na}", pos="center", size="normalsize")
    symbols.arrow((5, 6.6), (5, 5.0), width=1.5)
    symbols.label((5, 4.1), r"\mathrm{Na^+(am)}", pos="center", size="normalsize")
    symbols.label((5, 2.7), r"+\ \mathrm{e^-(am)}", pos="center", size="normalsize")
    symbols.text((5, 1.2), "am: in ammonia", size=FINE)


@figure("i1-05-same-blue-three-metals", size=(0.95 * FULL, 2.6), kind="drawing",
        alt="Three glasses with lithium, sodium and potassium in ammonia. All three liquids have the same blue. Under each one stands "
            "the ion, small, middle and large. Under each one also stands a rainbow in which the red end is dark in the same place.")
def same_blue(c):
    page(c, 0.95 * FULL, 2.6)
    for x, m, r in ((0.6, "Li", 0.3), (4.75, "Na", 0.42), (8.9, "K", 0.56)):
        flask(c, x, 3.4, 2.9, 2.9, BLUE, 0.72)
        ion(c, x + 0.85, 4.4, m, r, size=FINE)
        cloud(c, x + 2.1, 4.5, 0.5)

        def place(nm, x=x):
            return x + (nm - 400) * 2.9 / 350

        rainbow(c, place, 1.75, 2.65)
        for i in range(24):
            a, b = 630 + 120 * i / 24, 630 + 120 * (i + 1) / 24
            c.polygon([(place(a), 1.75), (place(b) + 0.012, 1.75), (place(b) + 0.012, 2.65), (place(a), 2.65)], fill="#111827",
                      opacity=min(0.95, 0.12 + i / 16), color=None)
        c.segment((x + 1.45, 3.3), (x + 1.45, 2.75), color="muted", width=0.9, arrow="->")
        c.polygon([(x, 1.75), (x + 2.9, 1.75), (x + 2.9, 2.65), (x, 2.65)], width=0.7)
        c.text((x + 1.45, 1.35), "red is missing", size=FINE)
    c.text((6.4, 0.5), "three ions, one electron, one colour", size=FINE, color=MARK)


@figure("i1-05-hole-for-an-electron", size=(0.8 * FULL, 2.95), kind="particles",
        alt="A blue cloud, the electron, in a round hole of radius 3.4 angstrom. Eight ammonia molecules stand around it with their "
            "hydrogen atoms inwards. An arrow marks the radius. A note says 100 cubic centimetres for a mole of holes.")
def hole(c):
    page(c, 0.8 * FULL, 2.95)
    k = 0.6                                                                    # cm for one angstrom
    r = (3 * 100e24 / 6.02214076e23 / (4 * math.pi)) ** (1 / 3)
    assert abs(r - 3.41) < 0.01
    x, y = 3.75, 3.75
    c.circle((x, y), k * 3.4, color="muted", width=0.9, dash="dashed")
    cloud(c, x, y, k * 3.15, words=False)
    c.label((x - 0.35, y + 0.3), "e^-", pos="center", color="white")
    for i in range(8):
        a = 45 * i + 22.5
        d = k * 3.4 + 0.88
        ammonia(c, x + d * math.cos(math.radians(a)), y + d * math.sin(math.radians(a)), a + 180, r=0.46)
    c.arrow((x, y), (x + k * 3.4 * math.cos(-0.1), y + k * 3.4 * math.sin(-0.1)), color=GOLD, width=1.8)
    c.label((x + 0.75, y - 0.12), r"3.4\ \mathrm{\AA}", pos="below", gap=4, size=FINE, color="white")
    for t, words in enumerate(("about 8 or 9", "ammonia molecules", "", r"$100\ \mathrm{cm^3}$ for", "a mole of holes")):
        if words:
            c.text((7.4, 5.3 - 0.52 * t), words, pos="right", gap=0, size=FINE)


@figure("i1-05-band-of-the-blue", size=(0.95 * FULL, 2.65), kind="spectrum",
        alt="A curve of the light that is swallowed, over the wavelength from 400 to 2400 nanometres. A narrow rainbow marks what the eye "
            "sees, from 400 to 750. The top of the curve is at 1550, far beyond. Its left tail reaches into the red end of the "
            "rainbow and is nearly zero in the blue.")
def band(c):
    page(c, 0.95 * FULL, 2.65)
    f = ph.Frame(c, (400, 2400), (0, 1.05), box=(0.9, 1.0, 11.6, 5.7))
    rainbow(c, lambda nm: f(nm, 0)[0], f(0, 0)[1], f(0, 1.05)[1])
    f.axes("", r"\text{light swallowed}", r"", "", xticks=range(400, 2401, 400), yticks=[], grid=False)
    c.text((11.95, 1.0), "nm", pos="right", gap=2, size=FINE)
    xs = np.linspace(410, 2380, 260)
    c.path([f(x, tail(x)) for x in xs], color="white", width=4.2)
    c.path([f(x, tail(x)) for x in xs], width=2.2)
    top = f(1239.84 / 0.80, 1.0)
    c.segment(f(1550, 0), top, color="muted", width=0.9, dash="dashed")
    c.point(top, r=3.0, color=PUSH)
    c.label((top[0] + 0.15, 1.75), r"1550\ \mathrm{nm},\ 0.80\ \mathrm{eV}", pos="right", gap=2, size=FINE, color=PUSH, halo=True)
    c.text(f(580, 0), STRUT + "what the eye sees", pos="below", gap=16, size=FINE)
    c.text(f(1550, 0), STRUT + "infrared, no colour for us", pos="below", gap=16, size=FINE)


def tail(nm, top=0.80, low=0.16, high=0.42, power=1.35):
    """A sketch of the band over the energy: steep on the low side and with a long tail to high energies."""
    e = 1239.84 / nm - top
    return math.exp(-math.log(2) * (e / low) ** 2) if e < 0 else 1 / (1 + (e / high) ** (2 * power))


@figure("i1-05-misconception-blue-ions", size=(0.95 * FULL, 2.45), kind="particles",
        alt="Two boxes with the same particles. Left, marked as wrong: the sodium ions are painted blue and the electrons are pale. "
            "Right, marked as right: the electrons are blue clouds, and the sodium ions have no blue.")
def blue_ions(c):
    page(c, 0.95 * FULL, 2.45)
    places = ((1.2, 1.2), (4.3, 2.5), (1.6, 3.7))
    holes = ((2.9, 1.9), (4.9, 0.95), (3.2, 3.8))
    for x0, good in ((0.15, False), (6.65, True)):
        c.rounded_rect(x0, 0.95, x0 + 5.95, 5.6, 0.14, fill="#F8FAFC", color="muted", width=0.8)
        for x, y in places:
            if good:
                ion(c, x0 + x, 0.75 + y, "Na", 0.42)
            else:
                c.circle((x0 + x, 0.75 + y), 0.42, fill=BLUE, width=0.6)
                c.label((x0 + x, 0.75 + y), r"\mathrm{Na}^+", pos="center", size=FINE, color="white")
        for x, y in holes:
            if good:
                cloud(c, x0 + x, 0.75 + y, 0.55)
            else:
                c.circle((x0 + x, 0.75 + y), 0.5, color="muted", width=1.0, dash="dashed")
                c.label((x0 + x, 0.75 + y), "e^-", pos="center", size=FINE)
        (tick if good else cross)(c, x0 + 0.35, 0.4)
        c.text((x0 + 0.75, 0.4), "the electrons have the colour" if good else "the ions have the colour", pos="right", gap=0, size=FINE)


@figure("i1-05-thin-to-strong", size=(FULL, 2.45), kind="particles",
        alt="Four glasses from thin to strong. First, two blue clouds and two ions, far apart. Second, more of them, and some stand "
            "together as pairs. Third, two layers, a bronze one on a blue one. Fourth, a bronze liquid in which the clouds have run "
            "together to one sea around the ions.")
def thin_to_strong(c):
    page(c, FULL, 2.45)
    w, h, y0 = 2.95, 3.9, 1.6
    for i, words in enumerate(("single electrons", "electrons and ions pair", "two layers", "one sea: a metal")):
        x = 0.15 + i * (w + 0.42)
        colour = ("#DCE6FB", "#C3D3F7", None, tint(BRONZE, 0.55))[i]
        flask(c, x, y0, w, h, colour, 0.85)
        top = y0 + 0.85 * h
        if i == 2:
            mid = y0 + 0.45 * h
            c.polygon([(x + 0.04, y0 + 0.04), (x + w - 0.04, y0 + 0.04), (x + w - 0.04, mid), (x + 0.04, mid)], fill="#C3D3F7", color="none", width=0)
            c.polygon([(x + 0.04, mid), (x + w - 0.04, mid), (x + w - 0.04, top), (x + 0.04, top)], fill=tint(BRONZE, 0.55), color="none", width=0)
            c.segment((x + 0.04, mid), (x + w - 0.04, mid), width=0.8)
        ions, holes = (
            (((0.7, 2.6), (2.2, 0.75)), ((2.1, 2.5), (0.75, 0.9))),
            (((0.45, 0.55), (2.1, 1.05), (0.6, 2.3), (2.3, 2.75)), ((1.13, 0.55), (1.45, 1.5), (1.25, 2.6), (2.3, 2.05))),
            (((0.5, 0.55), (2.3, 1.1), (0.5, 2.2), (1.2, 2.85), (1.75, 2.2), (2.45, 2.85)), ((1.2, 0.6), (1.6, 1.15))),
            (((0.5, 0.5), (1.5, 0.5), (2.45, 0.5), (0.95, 1.35), (2.0, 1.35), (0.5, 2.15), (1.5, 2.15), (2.45, 2.15), (0.95, 2.9), (2.0, 2.9)), ()),
        )[i]
        for u, v in holes:
            cloud(c, x + u, y0 + v, 0.4, size=FINE)
        for u, v in ions:
            ion(c, x + u, y0 + v, "Na", 0.27, show="none")
            c.label((x + u, y0 + v), "+", pos="center", size=FINE)
        c.text((x + w / 2, 1.1), words, size=FINE)
    c.arrow((0.4, 0.45), (13.0, 0.45), color=BRONZE, width=1.8)
    c.text((6.7, 0.45), "more metal", pos="below", gap=1, size=FINE, color=PUSH)


@figure("i1-05-conductivity-dips", size=(0.95 * FULL, 3.0), kind="graph",
        alt="A graph with factors of ten on both axes. The conductivity of a mole of sodium in ammonia starts at 1034 in the thinnest "
            "solution, falls to 478 near 0.07 mole per litre, and then climbs steeply to 82,490 near 2 mole per litre. The points "
            "are those of Kraus.")
def dips(c):
    page(c, 0.95 * FULL, 3.0)
    f = ph.Frame(c, (-5, 0.6), (2.4, 5.2), box=(1.7, 0.95, 11.2, 6.3))
    f.axes(r"\text{mol/L}", r"\text{conductivity of a mole, }\mathrm{cm^2/(ohm\,mol)}", "", "", xticks=range(-5, 1), yticks=(3, 4, 5),
           xticklabels=("0.00001", "0.0001", "0.001", "0.01", "0.1", "1"), yticklabels=("1000", "10{,}000", "100{,}000"))
    pts = sorted((1 / float(r["V_L_per_mol"]), float(r["value"])) for r in D.read("ammonia.csv") if r["table"] == "CL")
    c.path([f(math.log10(a), math.log10(b)) for a, b in pts], color="muted", width=1.0)
    for a, b in pts:
        c.point(f(math.log10(a), math.log10(b)), r=2.8, color=BLUE if a < 0.5 else BRONZE)
    low = min(pts, key=lambda p: p[1])
    assert low[1] == 478.3 and pts[0][1] == 1034 and pts[-1][1] == 82490 and 172 < 82490 / 478.3 < 173
    c.label(f(math.log10(pts[0][0]), 3 + math.log10(1.034)), "1034", pos="above", gap=6, size=FINE)
    c.label(f(math.log10(low[0]), math.log10(low[1])), "478", pos="below", gap=6, size=FINE)
    c.label(f(math.log10(pts[-1][0]), math.log10(pts[-1][1])), "82{,}490", pos="left", gap=6, size=FINE)
    c.text(f(-3.2, 2.55), "electrons and ions pair", size=FINE, color=BLUE)
    c.text(f(-0.95, 4.35), "the holes run together", pos="left", size=FINE, color=PUSH)


@figure("i1-05-electron-in-water-too", size=(0.95 * FULL, 2.9), kind="spectrum",
        alt="Two curves of swallowed light over the energy from 0 to 3.5 electronvolts. In ammonia the top is at 0.80, in the infrared. "
            "In water it is at 1.72, at 720 nanometres, on the edge of the red. A rainbow marks what the eye sees, from 1.65 to 3.1. "
            "Beside the curves stands: in ammonia, long if nothing reacts; in water, 300 millionths of a second.")
def in_water(c):
    page(c, 0.95 * FULL, 2.9)
    f = ph.Frame(c, (0, 3.4), (0, 1.05), box=(0.7, 1.0, 11.3, 5.1))
    rainbow(c, lambda nm: f(1239.84 / nm, 0)[0], f(0, 0)[1], f(0, 1.05)[1])
    f.axes(r"\mathrm{eV}", r"\text{light swallowed}", "", "", xticks=(0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0), yticks=[], grid=False)
    assert abs(1239.84 / 720 - 1.72) < 0.003
    for top, low, high, colour in ((0.80, 0.16, 0.42, "#111827"), (1.722, 0.36, 0.55, PULL)):
        xs = np.linspace(0.18, 3.35, 260)
        pts = [f(e, tail(1239.84 / e, top, low, high)) for e in xs]
        c.path(pts, color="white", width=4.4)
        c.path(pts, color=colour, width=2.3)
        c.point(f(top, 1.0), r=3.0, color=colour)
    c.text((f(0.80, 0)[0] - 0.5, 6.6), "in ammonia", size=FINE)
    c.text((f(0.80, 0)[0] - 0.5, 6.1), "stays long", size=FINE)
    c.text((f(1.72, 0)[0] + 0.4, 6.6), "in water", size=FINE, color=PULL, pos="center")
    c.text((f(1.72, 0)[0] + 0.4, 6.1), "gone in 0.3 thousandths of a second", size=FINE, color=PULL, pos="center")
    c.text(f(0.8, 0), STRUT + "infrared", pos="below", gap=16, size=FINE)
    c.text(f(2.4, 0), STRUT + "what the eye sees", pos="below", gap=16, size=FINE)


@figure("i1-05-check-who-makes-blue", size=(0.95 * FULL, 2.4), kind="particles",
        alt="Three numbered cards. In 1 the metal ions are blue. In 2 the ammonia molecules are blue. In 3 a blue cloud, the electron, "
            "sits in a hole between ammonia molecules, and a pale ion stands by.")
def who(c):
    page(c, 0.95 * FULL, 2.4)
    w = 4.05
    for i in range(3):
        x = 0.08 + i * (w + 0.18)
        card(c, x, 0.1, x + w, 5.95)
        c.circle((x + 0.5, 5.45), 0.29, fill=tint(GOLD, 0.6), width=0.8)
        c.label((x + 0.5, 5.45), str(i + 1), pos="center", size=FINE)
        if i == 0:
            for u, v in ((1.0, 1.3), (2.9, 2.0), (1.5, 3.4)):
                c.circle((x + u, 0.4 + v), 0.42, fill=BLUE, width=0.6)
                c.label((x + u, 0.4 + v), r"\mathrm{M}^+", pos="center", size=FINE, color="white")
            for u, v in ((2.2, 0.9), (3.2, 3.6)):
                c.label((x + u, 0.4 + v), "e^-", pos="center", size=FINE)
        if i == 1:
            for u, v in ((0.9, 1.2), (2.2, 0.9), (3.2, 1.9), (1.2, 2.7), (2.4, 3.1), (3.2, 4.0)):
                c.circle((x + u, 0.4 + v), 0.36, fill=BLUE, width=0.6)
                c.label((x + u, 0.4 + v), r"\mathrm{NH_3}", pos="center", size="scriptsize", color="white")
            c.label((x + 0.75, 4.15), r"\mathrm{M}^+", pos="center", size=FINE)
            c.label((x + 2.2, 2.45), "e^-", pos="center", size=FINE)
        if i == 2:
            for j in range(7):
                a = 360 * j / 7 + 10
                ammonia(c, x + 1.65 + 1.17 * math.cos(math.radians(a)), 2.0 + 1.17 * math.sin(math.radians(a)), a + 180, r=0.27)
            cloud(c, x + 1.65, 2.0, 0.72)
            c.circle((x + 3.2, 4.3), 0.4, fill="#D5DBE1", width=0.6)
            c.label((x + 3.2, 4.3), r"\mathrm{M}^+", pos="center", size=FINE)
    assert WRONG
