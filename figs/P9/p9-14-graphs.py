"""P9, Chapter 14: prices with their errors, the curve that gets flat, sunlight in its bands, the chain of losses, a layer of chlorophyll."""

import csv
import os

from _p9_gma import (
    BACK,
    DONE,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    PRICE,
    STAR,
    STORED,
    Plot,
    bold,
    figure,
    hue,
    np,
    page,
    rows,
    tint,
    value,
    way,
    words,
)

COLOURS = "real"                         # light in its colours
HERE = os.path.dirname(os.path.abspath(__file__))
JADE = {r["quantity"]: (float(r["value"]), float(r["error"])) for r in rows("leaf-account", "extract", "house-plants.csv") if r["plant"] == "Jade"}
SUN = [{k: float(v) for k, v in r.items()} for r in rows("leaf-account", "extract", "sunlight.csv")]


@figure("p9-14-one-value-many-leaves", size=(0.95 * FULL, 2.0), aspect="auto", kind="graph",
        alt="A line from 0 to 16 photons for one molecule of oxygen. A dashed line at 8 is the limit of the machine. A filled dot at 9.4 with a tiny error stands for 37 plants with C3. A filled dot at 14.5 with an error of 0.8 stands for five plants with C4.")
def price(c):
    """P9, Chapter 14, fig:gma-one-value."""
    page(c, 0.95 * FULL, 2.0)
    p = Plot(c, (0.6, 1.2, 12.3, 4.3), (0, 16), (0, 3))
    p.axes(xticks=range(0, 17, 2), xlabel="absorbed photons for one $\\mathrm{O_2}$", left=False)
    p.upright(8, 0, 3, color=INK, width=1.3)
    p.text(8, 3.3, "limit of the machine: 8")
    for y, what, err, name in ((2.1, "O2 for each absorbed photon, 37 plants with C3", 0.001, "37 plants with C$_3$: 9.4"), (0.9, "O2 for each absorbed photon, five plants with C4", 0.004, "5 plants with C$_4$: 14.5")):
        v = value(what)
        n, d = 1 / v, err / v**2
        c.segment(p.at(n - d, y), p.at(n + d, y), color=DONE, width=1.6)
        for s in (-1, 1):
            u = p.at(n + s * d, y)
            c.segment((u[0], u[1] - 0.12), (u[0], u[1] + 0.12), color=DONE, width=1.4)
        p.dots([n], [y], r=2.4, color=DONE)
        if n < 10:
            p.text(9.85, y, name, pos="right", color=DONE)
        else:
            p.text(13.3, y, name, pos="left", color=DONE)
    way(c, p.at(0.1, 0.5), p.at(7.9, 0.5), color=GREY, width=1.0)
    p.text(3.6, 0.95, "no leaf can pay less", color=GREY)


@figure("p9-14-glow-tells-the-traffic", size=(0.95 * FULL, 2.6), aspect="auto", kind="graph",
        alt="A sketch of the glow against time. The glow of the rested leaf is low. When the light goes on it rises within a second to a hill and falls over the next minutes to a low level. Two thin spikes stand for strong short flashes: a high one on the rested leaf and a lower one after some minutes, when the valve is open.")
def traffic(c):
    """P9, Chapter 14, fig:gma-traffic. All heights and times are invented."""
    page(c, 0.95 * FULL, 2.6)
    p = Plot(c, (0.8, 1.0, 12.4, 5.7), (0, 10), (0, 10))
    p.axes(ylabel="glow")
    c.arrow((12.0, 1.0), (12.6, 1.0), color=INK, width=0.9)
    p.room(2.0, 3.2, color=STAR, k=0.88)
    t = np.linspace(2.0, 3.2, 60)
    rise = 1.8 + 4.6 * (1 - np.exp(-(t - 2.0) / 0.35)) / (1 - np.exp(-1.2 / 0.35))
    late = np.linspace(3.2, 9.8, 200)
    fall = 2.4 + 4.0 * np.exp(-(late - 3.2) / 1.6)
    p.points([0, 2.0], [1.8, 1.8], color=GLOW, width=1.8)
    p.points(t, rise, color=GLOW, width=1.8)
    p.points(late, fall, color=GLOW, width=1.8)
    p.points([1.0, 1.05, 1.15, 1.25], [1.8, 9.2, 9.2, 1.8], color=STAR, width=1.4)
    f = float(np.interp(7.6, late, fall))
    p.points([7.6, 7.65, 7.75, 7.85], [f, 5.6, 5.6, f], color=STAR, width=1.4)
    for a, b, s in ((0, 2, "dark"), (2, 3.2, "1 second"), (3.2, 10, "the next minutes")):
        p.text((a + b) / 2, -0.8, s, color=GREY)
    p.text(1.4, 9.0, "strong flash: all traps are busy", pos="right", color=STAR)
    p.text(8.0, 5.5, "the same flash", pos="right", color=STAR)
    p.show("the queue grows", (4.4, 7.6), 3.0, 6.0, pos="right")
    p.text(4.5, 1.3, "enzymes awake, valve open", pos="right")
    p.text(0.1, 1.0, "traps open", pos="right")


def uptake(light, theta=0.7):
    """Carbon dioxide taken by "Jade": a bent hyperbola with the measured slope, the measured breath and the measured value at 1200."""
    slope, breath, top = JADE["CO2 for each photon in weak light"][0], JADE["CO2 given off in the dark"][0], JADE["CO2 taken at 1200 umol photons/(m2 s)"][0]

    def gross(i, limit):
        s = slope * i + limit
        return (s - np.sqrt(s * s - 4 * theta * slope * i * limit)) / (2 * theta)

    low, high = top, 40.0
    for _ in range(60):
        limit = (low + high) / 2
        low, high = (limit, high) if gross(1200, limit) < top + breath else (low, limit)
    return gross(light, limit) - breath


@figure("p9-14-light-against-sugar", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Carbon dioxide taken up against light from 0 to 1400. Three filled dots: minus 0.45 in the dark, 0 at 8.8, and 9.0 with an error of 0.8 at 1200. A smooth curve rises quickly and bends to a flat line. A dashed straight line goes on steeply from the start and leaves the picture near 230.")
def flat(c):
    """P9, Chapter 14, fig:gma-light-sugar. Dots: Table 1 of falcioni2026, means of ten plants with their standard error."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.0, 1.15, 13.0, 6.6), (0, 1400), (-1, 12))
    p.axes(xticks=range(0, 1401, 200), yticks=(0, 4, 8, 12), xlabel="light in µmol of photons on 1 m² in 1 s", ylabel="$\\mathrm{CO_2}$ taken up, in µmol on 1 m² in 1 s", zero=True)
    slope, breath = JADE["CO2 for each photon in weak light"][0], JADE["CO2 given off in the dark"][0]
    zero, top = JADE["light at which gain and loss are equal"], JADE["CO2 taken at 1200 umol photons/(m2 s)"]
    assert abs(uptake(1200.0) - top[0]) < 1e-6 and abs(uptake(zero[0])) < 0.05 and slope * 1200 - breath > 60
    c.segment(p.at(0, -breath), p.at((12 + breath) / slope, 12), color=GREY, width=1.3, dash="dashed")
    p.curve(uptake, 0, 1400, color=DONE, width=1.8)
    p.dots([0, zero[0], 1200], [-breath, 0, top[0]], r=2.3, color=INK)
    c.segment(p.at(1200, top[0] - top[1]), p.at(1200, top[0] + top[1]), color=INK, width=1.3)
    for s in (-1, 1):
        u = p.at(1200, top[0] + s * top[1])
        c.segment((u[0] - 0.12, u[1]), (u[0] + 0.12, u[1]), color=INK, width=1.2)
    p.text(270, 11.2, "the slope of weak light goes on", pos="right", color=GREY)
    p.text(270, 10.2, "19 photons for one", pos="right", color=GREY)
    p.text(1200, 7.4, "measured: 127 photons for one")
    p.text(560, 5.9, "model", pos="right", color=DONE)
    p.show("measured in the dark and at zero gain", (130, 1.3), 14, 0.0, pos="right")


@figure("p9-14-colours-it-cannot-use", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bars of sunlight from 280 to 2500 nanometres, in watts for each nanometre. The bars between 400 and 700 are the highest, coloured from violet to red, and a bracket says 43 of 100 parts. The grey bars to the right, infrared, get lower and lower and have 52 of 100, and those to the left have 5.")
def colours(c):
    """P9, Chapter 14, fig:gma-colours. The bands of data/P9/leaf-account/extract/sunlight.csv."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.0, 1.15, 13.0, 5.6), (250, 2500), (0, 1.75))
    p.axes(xticks=(400, 700, 1000, 1500, 2000, 2500), yticks=(0, 0.5, 1.0, 1.5), xlabel="wavelength in nm", ylabel="energy in W on 1 m² for each nm")
    whole = sum(r["W_m2"] for r in SUN)
    seen = sum(r["W_m2"] for r in SUN if 400 <= r["from_nm"] < 700)
    left = SUN[0]["W_m2"]
    assert (round(whole), round(100 * seen / whole)) == (1000, 43)
    for r in SUN:
        a, b = r["from_nm"], min(r["to_nm"], 2500)
        if a >= 2500:
            continue
        y = r["W_m2"] / (r["to_nm"] - a)
        used = 400 <= a < 700
        colour = hue((a + b) / 2) if used else GREY
        c.polygon([p.at(a, 0), p.at(b, 0), p.at(b, y), p.at(a, y)], fill=tint(colour, 0.35 if used else 0.7), color="white" if used else GREY, width=0.6, layer=BACK)
    y = 1.66
    c.segment(p.at(400, y), p.at(700, y), color=DONE, width=1.6)
    for x in (400, 700):
        c.segment(p.at(x, y), p.at(x, y - 0.06), color=DONE, width=1.6)
    p.text(740, 1.66, bold(f"{100 * seen / whole:.0f} of 100") + " parts of the energy: a leaf makes sugar with them", pos="right", color=DONE)
    p.text(1250, 0.75, f"infrared: {100 * (whole - seen - left) / whole:.0f} of 100", pos="right", color=GREY)
    p.text(1250, 1.0, f"below 400 nm: {100 * left / whole:.0f} of 100", pos="right", color=GREY)


CHAIN = [100.0, 43.0]
CHAIN.append(CHAIN[-1] * 0.838)
CHAIN.append(CHAIN[-1] * STORED / (PRICE * 217.3))
CHAIN.append(CHAIN[-1] * 0.62)


@figure("p9-14-chain-of-losses", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Six bars under each other. Sunlight 100. Visible light 43. Absorbed by the leaf 36. Stored in sugar 8.4. Left after the breath 5.2. The last bar is hatched in another colour and has 1 to 2, what crops keep in the field. Beside each step stands what was lost.")
def chain(c):
    """P9, Chapter 14, fig:gma-chain."""
    page(c, FULL, 3.0)
    assert [round(x, 1) for x in CHAIN] == [100, 43, 36.0, 8.4, 5.2]
    x0, unit, high, step = 4.0, 0.085, 0.72, 1.22
    names = ("sunlight", "visible light", "taken by the leaf", "stored in sugar", "left after the breath", "crops in the field")
    lost = ("", "wrong colour", "passes or bounces off", "rich photons, falls, lost photons", "the plant feeds itself", "strong light, thirst, cold, soil, pests")
    for k, name in enumerate(names):
        y = 6.75 - step * k
        words(c, x0 - 0.2, y, name, pos="left")
        if k < 5:
            v = CHAIN[k]
            c.polygon([(x0, y - high / 2), (x0 + unit * v, y - high / 2), (x0 + unit * v, y + high / 2), (x0, y + high / 2)], fill=tint(DONE, 0.3), color=DONE, width=0.9)
            text, end = (f"{v:.0f}" if v > 10 else f"{v:.1f}"), v
        else:
            c.polygon([(x0, y - high / 2), (x0 + unit, y - high / 2), (x0 + unit, y + high / 2), (x0, y + high / 2)], fill=tint(STAR, 0.3), color=STAR, width=0.9)
            c.polygon([(x0 + unit, y - high / 2), (x0 + 2 * unit, y - high / 2), (x0 + 2 * unit, y + high / 2), (x0 + unit, y + high / 2)], fill="white", color=STAR, width=0.9)
            text, end = "1 to 2", 2
        words(c, x0 + unit * end + 0.2 if k else x0 + unit * end - 0.25, y, bold(text), pos="right" if k else "left", color=INK)
        if k:
            words(c, x0 + unit * end + 1.35, y, "lost: " + lost[k], pos="right", color=GREY)


@figure("p9-14-error-green-light-is-useless", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The share of the light that a layer of chlorophyll takes, from 400 to 700 nanometres. The thin line, a weak solution, is high in the blue and at 660 in the red and nearly zero in the green. The thick line, thirty times as many meetings, is near one in the blue and the red and stays above about one third in the green.")
def green(c):
    """P9, Chapter 14, fig:gma-green. 1 - 10^(-A) with A = 0.3 at 660 nm, and 30 times as much. Chlorophyll a in ether, data/P5/carrot-and-leaf."""
    page(c, FULL, 2.8)
    with open(os.path.join(HERE, "..", "..", "data", "P5", "carrot-and-leaf", "extract", "coefficients.csv"), newline="", encoding="utf-8") as f:
        table = [(float(r["wavelength_nm"]), float(r["chlorophyll_a"])) for r in csv.DictReader(f)]
    x = np.array([a for a, _ in table])
    e = np.array([max(b, 0.0) for _, b in table])
    keep = (x >= 400) & (x <= 700)
    x, e = x[keep], e[keep]
    peak = e[x > 600].max()
    thin, thick = 1 - 10 ** (-0.3 * e / peak), 1 - 10 ** (-9.0 * e / peak)
    p = Plot(c, (1.0, 1.15, 13.0, 6.1), (400, 700), (0, 1.05))
    p.axes(xticks=range(400, 701, 50), yticks=(0, 0.5, 1.0), xlabel="wavelength in nm", ylabel="share of the light that is taken")
    for a in range(400, 700, 10):
        c.polygon([p.at(a, 0), p.at(a + 10, 0), p.at(a + 10, 0.045), p.at(a, 0.045)], fill=hue(a + 5), color=None, layer=BACK)
    p.points(x, thin, color=INK, width=1.0)
    p.points(x, thick, color=DONE, width=2.6)
    mid = (x > 500) & (x < 560)
    assert 0.013 < thin[mid].min() < thin[mid].max() < 0.033 and 0.34 < thick[mid].min() < thick[mid].max() < 0.63
    p.text(530, 0.2, "a weak solution")
    p.text(600, 1.12, "thirty times as many meetings", color=DONE)
    p.text(500, 0.8, "model", color=GREY)


@figure("p9-14-problem-closing-traps", size=(0.95 * FULL, 2.9), aspect="auto", kind="graph",
        alt="The shares of three ways against the rate constant of the open traps from 0 to 2.00 per nanosecond. The traps rise from 0 over 71 percent at 1.00 to 83 percent. Heat falls from 87.5 over 25 to 15 percent. The glow falls from 12.5 over 4 to 2 percent.")
def closing(c):
    """P9, Chapter 14, fig:gma-problem-traps. Glow 0.05 and heat 0.35 per nanosecond."""
    page(c, 0.95 * FULL, 2.9)
    p = Plot(c, (1.0, 1.2, 12.3, 6.3), (0, 2), (0, 100))
    for y in range(20, 101, 20):
        c.segment(p.at(0, y), p.at(2, y), color=tint(GREY, 0.7), width=0.5, layer=BACK)
    p.axes(xticks=(0, 0.5, 1.0, 1.5, 2.0), yticks=range(0, 101, 20), xlabel="traps that are open, as a rate constant in $\\mathrm{ns^{-1}}$", ylabel="share in percent", fx="{:.1f}")
    p.curve(lambda k: 100 * k / (k + 0.4), color=DONE, width=2.0)
    p.curve(lambda k: 35 / (k + 0.4), color=HEAT, width=2.0)
    p.curve(lambda k: 5 / (k + 0.4), color=GLOW, width=2.0)
    p.text(1.5, 86, "traps", color=DONE)
    p.text(1.5, 25, "heat", color=HEAT)
    p.text(1.5, 7.5, "glow", color=GLOW)
    p.text(1.98, 95, "all open", pos="left", color=GREY)
    p.text(0.05, 95, "all busy", pos="right", color=GREY)


@figure("p9-14-problem-day-of-a-field", size=(0.95 * FULL, 2.6), aspect="auto", kind="graph",
        alt="Five bars under each other, energy on one square metre in a day. Sunlight 20 megajoules, visible 8.6, falls on leaves 6.88, stored 0.688, left after the breath 0.413.")
def field(c):
    """P9, Chapter 14, fig:gma-problem-field. Invented."""
    page(c, 0.95 * FULL, 2.6)
    x0, unit, high = 4.1, 0.36, 0.72
    for k, (name, v) in enumerate((("sunlight", 20), ("visible part", 8.6), ("caught by leaves", 6.88), ("stored by the machine", 0.688), ("left after the breath", 0.413))):
        y = 5.9 - 1.2 * k
        words(c, x0 - 0.2, y, name, pos="left")
        c.polygon([(x0, y - high / 2), (x0 + unit * v, y - high / 2), (x0 + unit * v, y + high / 2), (x0, y + high / 2)], fill=tint(DONE, 0.35), color=DONE, width=0.9)
        words(c, x0 + unit * v + 0.2, y, bold(f"{v:g}") + " MJ", pos="right")
    words(c, 12.4, 0.5, "1 m², one day", pos="left", color=GREY)


@figure("p9-14-problem-two-colours", size=(0.9 * FULL, 2.4), aspect="auto", kind="graph",
        alt="Three bars of oxygen in units that do not matter. Light of 650 nanometres 4.0, light of 700 nanometres 1.0, both together 7.5.")
def colours2(c):
    """P9, Chapter 14, fig:gma-problem-colours. Invented."""
    page(c, 0.9 * FULL, 2.4)
    x0, unit, high = 3.6, 0.95, 0.85
    for k, (name, v, parts) in enumerate((("650 nm", 4.0, (650,)), ("700 nm", 1.0, (735,)), ("both together", 7.5, (650, 735)))):
        y = 5.2 - 1.55 * k
        words(c, x0 - 0.2, y, name, pos="left")
        n = len(parts)
        for i, nm in enumerate(parts):
            a, b = y - high / 2 + i * high / n, y - high / 2 + (i + 1) * high / n
            c.polygon([(x0, a), (x0 + unit * v, a), (x0 + unit * v, b), (x0, b)], fill=tint(hue(nm), 0.35), color=hue(nm), width=0.8)
        words(c, x0 + unit * v + 0.2, y, bold(f"{v:.1f}"), pos="right")
    words(c, x0, 0.75, "oxygen, in units that do not matter", pos="right", color=GREY)
