"""E3, Chapter 5, the graphs. Every curve comes from the equations in _e3_05.py, and every measured point from its source."""

import csv
import os

from _e3_05 import (
    FULL,
    GREY,
    GREYS,
    INK,
    MARK,
    MEASURED,
    SUGAR,
    WATER,
    Plot,
    brown,
    browning,
    figure,
    math,
    np,
    page,
    rate,
    shade,
    slice_,
    surface,
    tint,
    words,
)

HOT = ("#B91C1C", "#B45309", "#0F6868")


@figure("e3-05-colour-against-time", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Three curves of the brown against the time in minutes for 160, 150 and 140 degrees Celsius. Each one is flat at first and then rises "
            "steadily. A dashed line at brown 3 meets them after about 6, 12 and 25 minutes.")
def colour_time(c):
    """E3, Chapter 5, fig:mad-colour-time."""
    page(c, FULL, 2.55)
    p = Plot(c, (1.5, 1.15, 12.6, 5.75), (0, 32), (0, 6))
    p.axes(range(0, 31, 5), range(7), "time (min)", "brown (steps of the grey scale)")
    for t, color, x, y in ((160, HOT[0], 9.2, 5.5), (150, HOT[1], 19.3, 5.5), (140, HOT[2], 29.6, 4.2)):
        k = float(rate(110, t, 1 / 3))
        p.curve(lambda u, k=k: brown(k * u), 0, min(32, 7.0 / k), color, 1.8)
        p.text(x, y, f"{t} °C", color, pos="left")
    p.level(3)
    for t in (160, 150, 140):
        x = 3.9475 / float(rate(110, t, 1 / 3))
        p.upright(x, 0, 3, GREY, 0.8, "dotted")
        c.circle(p.at(x, 3), 0.08, fill=INK, color=INK, width=0.4, layer=MARK)
    p.text(0.4, 3.32, "equal brown", GREY, pos="right")


@figure("e3-05-factor-for-ten-degrees", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="The factor for ten degrees against the temperature from 0 to 200 degrees Celsius for 50, 100 and 120 kilojoules per mole. All three fall. "
            "The curve of 100 goes from 3.9 at 20 degrees to 1.9 at 150. A dashed line marks the factor 2.")
def factor(c):
    """E3, Chapter 5, fig:mad-factor."""
    page(c, FULL, 2.4)
    p = Plot(c, (1.5, 1.15, 12.6, 5.35), (0, 200), (1, 6))
    p.axes(range(0, 201, 50), range(1, 7), "temperature at the start (°C)", "factor for 10 °C more")
    q = lambda e: lambda t: np.exp(e * 1e4 / (8.314 * (t + 273.15) * (t + 283.15)))
    for e, color, x, y in ((120, HOT[0], 42, 4.35), (100, HOT[1], 24, 2.72), (50, HOT[2], 5, 1.6)):
        p.curve(q(e), 5.6 if e == 120 else 0, 200, color, 1.8)
        p.text(x, y, f"{e} kJ/mol", color, pos="right")
    p.level(2)
    p.text(198, 2.28, "twice as fast", GREY, pos="left")
    for t in (20, 150):
        c.circle(p.at(t, q(100)(t)), 0.09, fill=HOT[1], color=HOT[1], width=0.4, layer=MARK)
    p.text(23, 4.12, "shelf", pos="right")
    p.text(152, 1.62, "oven")


@figure("e3-05-wet-stays-at-100", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Temperature against time for two surfaces on a plate of 180 degrees Celsius. The dry one rises at once towards 180. "
            "The wet one rises to 100, stays there for about 40 seconds until its water is gone, and then rises too.")
def wet(c):
    """E3, Chapter 5, fig:mad-wet-100."""
    page(c, FULL, 2.4)
    p = Plot(c, (1.6, 1.15, 12.6, 5.35), (0, 4), (0, 200))
    p.axes(range(5), range(0, 201, 50), "time (min)", "temperature of the surface (°C)")
    t, dry = surface(180, 0, 4)
    p.points(t, dry, HOT[1], 1.8)
    t, damp = surface(180, 3, 4)
    p.points(t, damp, WATER, 1.8, "dashed")
    p.level(180, color=GREY, dash="dotted")
    p.text(3.95, 191, "plate", GREY, pos="left")
    p.text(0.72, 148, "dry", HOT[1], pos="left")
    p.text(1.75, 78, "wet: the heat goes into the vapour", WATER, pos="center")


@figure("e3-05-pan-with-sliders", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Brown against time for three pans. First a pan of 150 degrees with little water, second a pan of 180 degrees with much water, "
            "third a pan of 180 degrees with little water. The third is the fastest. The second starts last and then rises steeply.")
def pan(c):
    """E3, Chapter 5, fig:mad-pan."""
    page(c, FULL, 2.55)
    p = Plot(c, (1.5, 1.15, 12.6, 5.75), (0, 16), (0, 6))
    p.axes(range(0, 17, 2), range(7), "time (min)", "brown (steps of the grey scale)")
    for (hot, water), color, dash in (((150, 3), HOT[2], "solid"), ((180, 10), WATER, "dashed"), ((180, 3), HOT[0], "solid")):
        t, b = browning(hot, water, 24)
        n = int(np.searchsorted(b, 6.0)) if b[-1] > 6 else len(t)
        n = min(n, int(np.searchsorted(t, 16.0)))
        p.points(t[:n], b[:n], color, 1.8, dash)
    p.text(15.9, 0.85, "1: 150 °C, 3 g of water", HOT[2], pos="left")
    p.text(8.1, 5.1, "2: 180 °C, 10 g of water", WATER, pos="right")
    p.text(3.35, 5.7, "3: 180 °C, 3 g", HOT[0], pos="left")


@figure("e3-05-check-two-pans", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Brown against time for two pans, A and B, without their temperatures. Curve A stays at zero for longer and then rises steeply. "
            "Curve B starts earlier, rises less steeply and is crossed by A.")
def two_pans(c):
    """E3, Chapter 5, fig:mad-two-pans."""
    page(c, FULL, 2.3)
    p = Plot(c, (1.5, 1.15, 12.6, 5.1), (0, 14), (0, 6))
    p.axes(range(0, 15, 2), range(0, 7, 2), "time (min)", "brown (steps of the grey scale)")
    for (hot, water), color, dash in (((185, 26), INK, "solid"), ((155, 0), INK, "dashed")):
        t, b = browning(hot, water, 14)
        n = int(np.searchsorted(b, 6.0)) if b[-1] > 6 else len(t)
        p.points(t[:n], b[:n], color, 1.8, dash)
    p.text(9.0, 5.6, "A")
    p.text(13.0, 4.55, "B")


@figure("e3-05-water-and-browning", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="The rate of the browning against the water activity from 0 to 1. The curve is a hill. It is low on the left, highest from 0.5 to 0.8, "
            "and low again on the right.")
def hill(c):
    """E3, Chapter 5, fig:mad-water-hill."""
    page(c, FULL, 2.3)
    p = Plot(c, (1.0, 1.15, 12.6, 5.1), (0, 1), (0, 1.12))
    p.axes([0, 0.2, 0.4, 0.6, 0.8, 1], (), "water activity", "browning (no scale)", fx="{:.1f}")
    p.room(0.5, 0.8, SUGAR, 0.86)
    f = lambda a: 1.0 / (1 + np.exp(-(a - 0.42) / 0.065)) / (1 + np.exp((a - 0.885) / 0.045))
    p.curve(f, 0, 1, SUGAR, 1.9)
    p.text(0.16, 0.62, "the partners")
    p.text(0.16, 0.5, "cannot move")
    p.text(0.65, 0.42, "fastest")
    p.text(0.65, 0.3, "0.5 to 0.8")
    p.text(0.99, 0.98, "water opens", pos="left")
    p.text(0.99, 0.86, "the imine", pos="left")


def table():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "../../data/E3/acrylamide-potatoes/extract/potatoes.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


@figure("e3-05-potatoes-differ", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Five bars for the acrylamide in heated flour in milligrams per kilogram: Harmony 21.8, Pentland Dell 9.0, Desiree 6.5, "
            "Maris Piper 4.8 and Lady Claire 2.5.")
def potatoes(c):
    """E3, Chapter 5, fig:mad-potatoes."""
    page(c, FULL, 2.45)
    want = ("Harmony", "Pentland Dell", "Desiree", "Maris Piper", "Lady Claire")
    rows = {r["variety"]: float(r["acrylamide_ug_per_kg"]) for r in table() if r["site"] == "Doncaster" and r["months"] == "2"}
    p = Plot(c, (3.3, 1.15, 12.6, 5.75), (0, 24), (0, 5))
    p.axes(range(0, 25, 5), (), "acrylamide in heated flour (mg/kg)")
    for k, name in enumerate(want):
        v, y = rows[name] / 1000, 4.5 - k
        a, b = p.at(0, y - 0.31), p.at(v, y + 0.31)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(SUGAR, 0.45), color=SUGAR, width=0.9)
        words(c, a[0] - 0.2, p.at(0, y)[1], name, pos="left")
        words(c, b[0] + 0.15, p.at(0, y)[1], f"{v:.1f}", pos="right")


@figure("e3-05-problem-brown-curve", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Brown against time in weeks from 0 to 40 for a room of 40 degrees and one of 30 degrees Celsius. The first reaches brown 3 after about "
            "8 weeks and the second after about 28 weeks.")
def problem_curve(c):
    """E3, Chapter 5, fig:mad-problem-curve."""
    page(c, FULL, 2.3)
    p = Plot(c, (1.5, 1.15, 12.6, 5.1), (0, 40), (0, 5))
    for x in range(0, 41, 4):
        p.upright(x, color="#E5E7EB", width=0.6, dash="solid")
    for y in range(1, 6):
        p.level(y, color="#E5E7EB", width=0.6, dash="solid")
    p.axes(range(0, 41, 4), range(6), "time (weeks)", "brown (steps of the grey scale)")
    p.curve(lambda t: brown(0.5 * t), 0, 11.99, HOT[0], 1.8)
    p.curve(lambda t: brown(0.1408 * t), 0, 40, HOT[2], 1.8)
    p.text(9.6, 4.6, "40 °C", HOT[0], pos="left")
    p.text(35.5, 4.6, "30 °C", HOT[2], pos="left")


@figure("e3-05-problem-arrhenius", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Four measured points on a logarithmic scale against the temperature: 0.027 marks a week at 4 degrees Celsius, 0.076 at 25, 0.15 at 35 "
            "and 0.24 at 45.")
def arrhenius(c):
    """E3, Chapter 5, fig:mad-problem-arrhenius."""
    page(c, FULL, 2.4)
    p = Plot(c, (2.0, 1.15, 12.6, 5.35), (0, 50), (math.log10(0.02), math.log10(0.5)))
    p.axes(range(0, 51, 10), (), "temperature (°C)", "marks lost in a week")
    for v in (0.02, 0.05, 0.1, 0.2, 0.5):
        y = p.at(0, math.log10(v))[1]
        c.segment((1.91, y), (2.0, y), color="ink", width=0.6)
        words(c, 1.84, y, f"{v:g}", pos="left")
        p.level(math.log10(v), color="#E5E7EB", width=0.6, dash="solid")
    for t, v, dx, pos in ((4, 0.027, 1.4, "right"), (25, 0.076, 1.4, "right"), (35, 0.15, -1.4, "left"), (45, 0.24, -1.4, "left")):
        c.circle(p.at(t, math.log10(v)), 0.1, fill=MEASURED, color=MEASURED, width=0.4, layer=MARK)
        p.text(t + dx, math.log10(v), f"{v:g}", pos=pos)


@figure("e3-05-lab-seven-grey-fields", size=(FULL, 3.55), aspect="auto", kind="graph",
        alt="Above, seven fields from white, 0, to nearly black, 6. Below, twelve slices in three rows. At 130 degrees Celsius after 10, 20, 30 and "
            "40 minutes, at 140 after 5, 10, 15 and 20, at 150 after 3, 6, 9 and 12. In each row the slices get darker.")
def fields(c):
    """E3, Chapter 5, fig:mad-grey-fields."""
    page(c, FULL, 3.55)
    for k, g in enumerate(GREYS):
        x = 1.75 + 1.65 * k
        c.polygon([(x, 7.55), (x + 1.4, 7.55), (x + 1.4, 8.6), (x, 8.6)], fill=g, color=INK, width=0.7)
        words(c, x + 0.7, 7.2, f"{k}")
    words(c, 1.45, 8.07, "scale", pos="left")
    for row, (t, times) in enumerate(((130, (10, 20, 30, 40)), (140, (5, 10, 15, 20)), (150, (3, 6, 9, 12)))):
        y = 4.95 - 2.2 * row
        k = float(rate(105, t, 0.5))
        words(c, 1.45, y + 0.65, f"{t} °C", pos="left")
        for n, m in enumerate(times):
            x = 3.1 + 2.75 * n
            slice_(c, x, y, 2.1, 1.35, fill=shade(float(brown(k * m)), GREYS), inside=None)
            words(c, x, y - 0.35, f"{m} min")
