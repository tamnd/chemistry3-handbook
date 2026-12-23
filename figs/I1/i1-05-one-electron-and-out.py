"""I1, Chapter 5, the opening and Section 1: five soft metals, one electron above a full shell, and the light of the flame."""

import math
from itertools import pairwise

from _i1_05 import (
    DENSE,
    FINE,
    FIRST,
    MARK,
    MELT,
    PULL,
    PUSH,
    SECOND,
    SHADE,
    STRUT,
    D,
    M,
    bar,
    card,
    lines,
    page,
    thousands,
)
from chb.figlib import FULL, figure, photo
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them


@figure("i1-05-opening-blue-and-bronze", size=(FULL, 2.3), kind="photograph",
        alt="Two photographs of a glass flask with three necks among white pieces of a cooling mixture. Left, the liquid is so "
            "dark that it looks nearly black. Right, the liquid shines golden and copper brown.")
def opening(c):
    page(c, FULL, 2.3)
    w = 6.55
    photo.show(c, photo.read("photos/lithium-ammonia-thin"), width=w, at=(0.05, 5.75), credit=False)
    photo.show(c, photo.read("photos/lithium-ammonia-strong"), width=w, at=(6.85, 5.75), credit=False)
    c.text((0.05 + w / 2, 0.55), "little lithium: blue, nearly black", size=FINE)
    c.text((6.85 + w / 2, 0.55), "much lithium: like bronze", size=FINE)


@figure("i1-05-five-soft-metals", size=(0.95 * FULL, 2.95), kind="photograph",
        alt="A photograph of five samples. Two glass bottles with grey stoppers hold grey pieces of lithium and sodium under a "
            "clear oil. Beside them lie three closed glass tubes, each smaller than the one before: potassium with a blue "
            "film, rubidium like silver, and a thin one with caesium like pale gold.")
def five(c):
    page(c, 0.95 * FULL, 2.95)
    p = photo.show(c, photo.read("photos/alkali-metals"), width=8.95, at=(0.05, 7.4), credit=False)
    c.text((9.2, 6.6), "lithium and sodium", pos="right", gap=0, size=FINE)
    c.text((9.2, 6.1), "lie under oil", pos="right", gap=0, size=FINE)
    c.text((9.2, 3.0), "potassium, rubidium", pos="right", gap=0, size=FINE)
    c.text((9.2, 2.5), "and caesium are", pos="right", gap=0, size=FINE)
    c.text((9.2, 2.0), "sealed in glass", pos="right", gap=0, size=FINE)
    assert p.photo.width == 640


@figure("i1-05-melting-and-density", size=(0.95 * FULL, 2.45), kind="graph",
        alt="Two graphs over the five metals. Left, the melting point falls from 180.5 degrees Celsius for lithium over 97.8, "
            "63.7 and 39.3 to 28.5 for caesium, close to a line for a room at 25 degrees. Right, the density grows from 0.53 "
            "to 1.93 grams per cubic centimetre, with a step back from 0.97 for sodium to 0.86 for potassium. The first three "
            "stand under the line of water.")
def melting(c):
    page(c, 0.95 * FULL, 2.45)
    for x0, values, top, ticks, unit, name, digits, line, words in (
            (1.0, MELT, 200, range(0, 201, 50), r"^\circ\mathrm{C}", r"\text{melts at}", 1, 25, "a warm room"),
            (7.6, DENSE, 2.0, (0, 0.5, 1.0, 1.5, 2.0), r"\mathrm{g/cm^3}", r"\text{density}", 2, 1.0, "water")):
        f = ph.Frame(c, (0, 5), (0, top), box=(x0, 0.75, x0 + 5.0, 5.2))
        f.axes("", name, "", unit, xticks=[], yticks=list(ticks))
        c.segment(f(0, line), f(5, line), color=PULL, width=1.2, dash="dashed")
        pts = [f(i + 0.5, values[m]) for i, m in enumerate(M)]
        c.path(pts, color="muted", width=1.0)
        for i, (m, p) in enumerate(zip(M, pts, strict=True)):
            c.point(p, r=3.6, color=PUSH)
            below = (name.endswith("density}") and m in ("K", "Li")) or m == "Li"
            side = "right" if m == "Li" and top == 200 else "below" if below else "above"
            c.label(p, f"{values[m]:.{digits}f}", pos=side, gap=6, size=FINE, halo=True)
            c.label(f(i + 0.5, 0), rf"\mathrm{{{m}}}", pos="below", gap=4, size=FINE)
        if top == 200:
            c.text(f(0.08, line), words, pos="above right", gap=2, size=FINE, color=PULL)
        else:
            c.text(f(4.95, line), words, pos="above left", gap=2, size=FINE, color=PULL)


@figure("i1-05-one-electron-above-a-shell", size=(0.95 * FULL, 2.6), kind="graph",
        alt="Bars for five metals. A short bar is the price of the first electron: 520, 496, 419, 403 and 376 kilojoule per mole. A "
            "long bar is the price of the second one: 7298, 4562, 3051, 2633 and 2234. The long bars get shorter down the group, "
            "and even the last is six times as long as its short one.")
def above_a_shell(c):
    page(c, 0.95 * FULL, 2.6)
    k = 10.0 / 7600
    c.text((1.0, 6.2), "price of an electron, kJ/mol", pos="right", gap=0, size=FINE)
    for i, m in enumerate(M):
        y = 5.05 - 1.12 * i
        c.label((0.75, y + 0.05), rf"\mathrm{{{m}}}", pos="left", gap=0)
        bar(c, 1.0, y + 0.06, 1.0 + k * FIRST[m], y + 0.42, PUSH, 0.95)
        bar(c, 1.0, y - 0.38, 1.0 + k * SECOND[m], y - 0.02, MARK, 0.55)
        c.label((1.0 + k * FIRST[m], y + 0.24), str(round(FIRST[m])), pos="right", gap=4, size=FINE, color=PUSH)
        c.label((1.0 + k * SECOND[m], y - 0.2), str(SECOND[m]), pos="right", gap=4, size=FINE, color=MARK)
    c.text((8.4, 1.75), "first electron", pos="right", gap=4, size=FINE, color=PUSH)
    c.text((8.4, 1.15), "second electron", pos="right", gap=4, size=FINE, color=MARK)
    bar(c, 7.9, 1.6, 8.4, 1.9, PUSH, 0.95)
    bar(c, 7.9, 1.0, 8.4, 1.3, MARK, 0.55)
    c.path([(1.0, 0.05), (1.0, 5.75)], width=1.0)
    assert 5.9 < SECOND["Cs"] / FIRST["Cs"] < 6 and 14 < SECOND["Li"] / FIRST["Li"] < 14.1


def light(nm):
    """A colour of the page for light of a wavelength, only for the eye: red beyond 620 nm, darker toward 750 nm."""
    stops = [(400, (70, 0, 110)), (440, (30, 40, 220)), (490, (0, 170, 220)), (530, (30, 180, 40)), (575, (235, 215, 20)),
             (600, (245, 140, 10)), (630, (230, 30, 20)), (700, (150, 0, 10)), (760, (40, 0, 5))]
    nm = min(max(nm, 400), 760)
    for (a, p), (b, q) in pairwise(stops):
        if nm <= b:
            t = (nm - a) / (b - a)
            return "#" + "".join(f"{round(u + t * (v - u)):02X}" for u, v in zip(p, q, strict=True))
    return "#280005"


@figure("i1-05-data-flame-lines", size=(0.95 * FULL, 2.75), kind="spectrum",
        alt="Five dark bands, one for each metal, over a scale from 400 to 900 nanometres. Lithium has a red line at 670.8. Sodium "
            "has a yellow one at 589.0. Potassium has two at 766.5 and 769.9, at the edge of what the eye sees. Rubidium has two "
            "at 780.0 and 794.8, and caesium two at 852.1 and 894.4, all three pairs drawn white. Under the bands stands the "
            "rainbow that the eye sees.")
def flame(c):
    page(c, 0.95 * FULL, 2.75)

    def x(nm):
        return 1.0 + (nm - 400) * 9.4 / 500

    rows = {m: [float(r["nm"]) for r in D.read("lines.csv") if r["element"] == m] for m in M}
    printed = {"Li": "670.8", "Na": "589.0", "K": "766.5, 769.9", "Rb": "780.0, 794.8", "Cs": "852.1, 894.4"}
    for i, m in enumerate(M):
        y = 6.0 - 0.95 * i
        bar(c, 1.0, y, 10.4, y + 0.62, "#1F2328", 1)
        c.label((0.8, y + 0.31), rf"\mathrm{{{m}}}", pos="left", gap=0)
        assert [f"{v:.1f}" for v in rows[m]] == printed[m].split(", ")
        for v in rows[m]:
            c.segment((x(v), y + 0.03), (x(v), y + 0.59), color=light(v) if v < 700 else "#F3F4F6", width=2.4 if m != "K" else 1.6)
        c.text((10.55, y + 0.31), printed[m], pos="right", gap=0, size=FINE)
    n = 70
    for i in range(n):
        a, b = 400 + 350 * i / n, 400 + 350 * (i + 1) / n
        c.polygon([(x(a), 1.25), (x(b) + 0.02, 1.25), (x(b) + 0.02, 1.75), (x(a), 1.75)], fill=light((a + b) / 2), color="none", width=0)
    c.text((x(752), 1.5), "the eye sees no more", pos="right", gap=4, size=FINE)
    c.arrow((1.0, 1.1), (10.75, 1.1), width=1.0)
    for v in range(400, 901, 100):
        c.segment((x(v), 1.1), (x(v), 0.98), width=0.8)
        c.label((x(v), 1.0), str(v), pos="below", gap=3, size=FINE)
    c.text((10.8, 1.1), "nm", pos="right", gap=2, size=FINE)
    c.text((0.8, 0.25), STRUT, pos="right", size=FINE)


@figure("i1-05-who-is-in-the-sea", size=(0.95 * FULL, 2.8), kind="graph",
        alt="A graph with steps of a factor of ten. For each metal a square shows the grams in a tonne of crust and a dot the grams "
            "in a cubic metre of sea water. Sodium has 23,600 and 10,800, close together. Potassium has 20,900 and 399. Lithium "
            "has 20 and 0.18, rubidium 90 and 0.12, caesium 3 and 0.0003. The gap grows from sodium to caesium.")
def rock_and_sea(c):
    page(c, 0.95 * FULL, 2.8)
    crust = {"Li": 20, "Na": 23600, "K": 20900, "Rb": 90, "Cs": 3}            # g in a tonne, refs/wikipediaabundances2026
    sea = {"Li": 0.18, "Na": 10800, "K": 399, "Rb": 0.12, "Cs": 0.0003}       # g in a cubic metre
    f = ph.Frame(c, (-5, 5), (0, 5), box=(1.0, 0.95, 11.2, 5.75))
    names = ["", "0.0001", "0.001", "0.01", "0.1", "1", "10", "100", "1000", "10{,}000", ""]
    f.axes(r"\mathrm{g}", "", "", "", xticks=range(-5, 6), yticks=[], xticklabels=names)
    for i, m in enumerate(M):
        y = 4.5 - i
        a, b = f(math.log10(sea[m]), y), f(math.log10(crust[m]), y)
        c.segment(a, b, color="muted", width=1.2)
        c.label((0.8, a[1]), rf"\mathrm{{{m}}}", pos="left", gap=0)
        c.point(a, r=4.0, color=PULL)
        bar(c, b[0] - 0.13, b[1] - 0.13, b[0] + 0.13, b[1] + 0.13, PUSH, 1, 0.5)
        c.label(a, thousands(sea[m]) if sea[m] >= 1 else f"{sea[m]:g}" if m != "Cs" else "0.0003", pos="left", gap=7, size=FINE, color=PULL, halo=True)
        c.label(b, thousands(crust[m]), pos="right", gap=7, size=FINE, color=PUSH, halo=True)
    c.point((1.3, 6.65), r=4.0, color=PULL)
    c.text((1.3, 6.65), "in a cubic metre of sea water", pos="right", gap=7, size=FINE, color=PULL)
    bar(c, 7.27, 6.52, 7.53, 6.78, PUSH, 1, 0.5)
    c.text((7.4, 6.65), "in a tonne of crust", pos="right", gap=7, size=FINE, color=PUSH)


@figure("i1-05-check-which-metal", size=(0.95 * FULL, 1.75), kind="drawing",
        alt="Four cards. A: floats on oil, 0.53 grams per cubic centimetre. B: melts at 28.5 degrees Celsius. C: is less dense than "
            "the metal above it. D: a yellow line at 589.0 nanometres.")
def which(c):
    page(c, 0.95 * FULL, 1.75)
    w = 3.0
    for i, (letter, colour, words) in enumerate((("A", SHADE["Li"], ("floats on oil,", "$0.53\\ \\mathrm{g/cm^3}$")),
                                                 ("B", SHADE["Na"], ("melts at", "$28.5\\ ^\\circ\\mathrm{C}$")),
                                                 ("C", SHADE["K"], ("is less dense", "than the metal", "above it")),
                                                 ("D", SHADE["Cs"], ("yellow line at", "$589.0\\ \\mathrm{nm}$")))):
        x = 0.1 + i * (w + 0.2)
        card(c, x, 0.15, x + w, 4.25)
        c.circle((x + 0.5, 3.7), 0.32, fill="#EEF1F4", width=0.9)
        c.text((x + 0.5, 3.7), letter, size=FINE)
        c.text((x + 2.1, 3.7), "?", size="normalsize", color=MARK)
        c.segment((x + 0.2, 3.15), (x + w - 0.2, 3.15), color="muted", width=0.6)
        lines(c, x + 0.25, 2.6, words, 0.55)
        assert colour
    assert DENSE["Li"] == 0.53 and MELT["Cs"] == 28.5 and DENSE["K"] < DENSE["Na"]
