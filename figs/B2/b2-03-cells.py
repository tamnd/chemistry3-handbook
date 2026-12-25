"""B2, Chapter 3: the quotient of ATP on a line, the fall in three cells, four cells for a check, the doubt, and the hill."""

import math

from _b2_03 import (
    CELLS,
    FULL,
    GIBBS,
    GREY,
    HEAT,
    INK,
    PHOSPHATE,
    REST,
    RIGHT,
    RT,
    STANDARD,
    STORE,
    WATER,
    Plot,
    adp,
    atp,
    fall,
    figure,
    near,
    page,
    phosphate,
    quotient,
    rect,
    tint,
    words,
)

COLI, RED, TIRED = "E. coli in glucose", "red blood cell", "tired"
NAME = {COLI: r"\textit{E. coli}", RED: "red blood cell", TIRED: "tired, invented"}
TINT = {COLI: RIGHT, RED: HEAT, TIRED: GREY}


@figure("b2-03-a-hundred-million", size=(FULL, 2.5), kind="graph",
        alt="A line of powers of ten from ten to the minus five to ten to the six. Three marks stand on the left: the red blood cell at 7.6 times ten to the minus five, E. coli "
            "at 1.2 times ten to the minus three, the tired cell at five times ten to the minus three. The standard mixture is at 1, and rest is at 1.4 times ten to the five.")
def line(c):
    page(c, FULL, 2.5)
    p = Plot(c, (0.9, 1.35, 12.7, 5.0), (1e-5, 1e6), (0, 1), logx=True)
    p.axes([10.0**k for k in range(-5, 7)], (), r"quotient $[\mathrm{ADP}]\,[\mathrm{P_i}]\,/\,[\mathrm{ATP}]$ in mol/L", left=False)
    p.room(1e-5, 1e-2, RIGHT, 0.9)
    words(c, p.u(3.2e-4), 5.3, "living cells", RIGHT)
    for name, high in ((RED, 0.17), (COLI, 0.37), (TIRED, 0.57)):
        q = quotient(*CELLS[name])
        c.segment(p.at(q, 0), p.at(q, high), color=TINT[name], width=1.6)
        c.point(p.at(q, high), color=TINT[name], r=2.4)
        words(c, p.u(q) + 0.15, p.v(high) + 0.05, NAME[name], TINT[name], pos="right")
    for q, said, ink in ((1.0, "all at 1 mol/L", INK), (REST, "rest", GIBBS)):
        c.segment(p.at(q, 0), p.at(q, 0.8), color=ink, width=1.6 if q > 1 else 1.0, dash="solid" if q > 1 else "dashed")
        words(c, p.u(q), p.v(0.8) + 0.25, said, ink)
    near(RT * math.log(REST), 30.5, 1)
    near(REST / quotient(*CELLS[COLI]) / 1e8, 1.2, 1)
    c.arrow(p.at(REST, 0.68), p.at(1.0, 0.68), color=GREY, both=True)
    words(c, p.u(math.sqrt(REST)), p.v(0.68) + 0.25, "30.5 kJ/mol", GREY)
    c.arrow(p.at(REST, 0.2), p.at(quotient(*CELLS[COLI]), 0.2), color=RIGHT, both=True)
    words(c, p.u(60), p.v(0.2) + 0.25, r"a factor of $10^8$, 48 kJ/mol", RIGHT)


@figure("b2-03-three-cells", size=(FULL, 2.7), kind="graph",
        alt="Three bars that hang from zero. Each has a pale part of 30.5 kilojoules for one mole and a dark part below. E. coli reaches minus 47.9, the red blood cell minus 55.0, "
            "and the tired cell minus 44.2.")
def cells(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.6, 0.5, 13.0, 5.75), (0, 3), (-60, 0))
    p.axes((), range(-60, 1, 10), "", r"$\Delta G$, kJ/mol", grid=True, bottom=False)
    p.level(0, color=INK, dash="solid", width=0.8)
    for k, name in enumerate((COLI, RED, TIRED)):
        u, w, g = p.u(k + 0.36), 0.8, fall(*CELLS[name])
        rect(c, u - w, p.v(STANDARD), u + w, p.v(0), tint(GIBBS, 0.78), GIBBS, 0.8)
        rect(c, u - w, p.v(g), u + w, p.v(STANDARD), tint(GIBBS, 0.3), GIBBS, 0.8)
        words(c, u, p.v(STANDARD / 2), "30.5")
        words(c, u, p.v((g + STANDARD) / 2), f"{STANDARD - g:.1f}")
        words(c, u, p.v(g) - 0.27, f"$-${-g:.1f}")
        words(c, u + 0.35, 6.15, NAME[name], TINT[name])
        t, d, f = CELLS[name]
        for j, (said, v) in enumerate((("ATP", t), ("ADP", d), (r"$\mathrm{P_i}$", f))):
            words(c, u + w + 0.15, p.v(-6) - 0.5 * j, f"{said} {v:g}", GREY, pos="right")
    words(c, p.u(0.36) + 0.95, p.v(-6) - 1.5, "mmol/L", GREY, pos="right")


FOUR = {"A": (5, 0.5, 6), "B": (5, 0.2, 2), "C": (2, 0.1, 6), "D": (3, 3, 8)}
for _name, _g in zip(FOUR, (-49.6, -54.8, -51.4, -43.0), strict=True):
    near(fall(*FOUR[_name]), _g, 1)


@figure("b2-03-check-tired-cell", size=(FULL, 2.7), kind="graph",
        alt="Four groups of three marks on a scale of powers of ten in millimoles for one litre. A: ATP 5, ADP 0.5, phosphate 6. B: 5, 0.2, 2. C: 2, 0.1, 6. D: 3, 3, 8.")
def check(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.5, 1.0, 13.0, 5.9), (0, 4), (0.05, 20), logy=True)
    p.axes((), (0.1, 1, 10), "", "mmol/L", fy="{:g}", grid=True)
    foot = p.frame[1]
    for k, (name, three) in enumerate(FOUR.items()):
        for j, (v, ink, said) in enumerate(zip(three, (PHOSPHATE, STORE, WATER), ("ATP", "ADP", r"$\mathrm{P_i}$"), strict=True)):
            u = p.u(k + 0.22 + 0.28 * j)
            rect(c, u - 0.28, foot, u + 0.28, p.v(v), tint(ink, 0.6), ink, 0.8)
            words(c, u, p.v(v) + 0.25, f"{v:g}")
            words(c, u, foot - 0.3, said)
        words(c, p.u(k + 0.5), 0.25, f"cell {name}")
        if k:
            c.segment((p.u(k), foot), (p.u(k), p.frame[3]), color=tint(GREY, 0.6), width=0.6)


U = math.sqrt(2 * (RT * math.log(1.1)) ** 2 + (RT * math.log(2)) ** 2)
near(U, 1.8, 1)


@figure("b2-03-data-doubts", size=(FULL, 2.4), kind="graph",
        alt="A line from minus 60 to minus 40 kilojoules for one mole. Three points with bars of plus and minus 1.8: the red blood cell at minus 55.0, E. coli at minus 47.9, the "
            "tired cell at minus 44.2. The bars of the first two are far apart; those of the last two nearly touch.")
def doubts(c):
    page(c, FULL, 2.4)
    p = Plot(c, (3.4, 1.2, 12.8, 5.6), (-60, -40), (0, 3))
    p.axes(range(-60, -39, 5), (), r"$\Delta G$ of ATP, kJ/mol", left=False)
    for k, name in enumerate((RED, COLI, TIRED)):
        g, y = fall(*CELLS[name]), 2.5 - k
        a, b = p.at(g - U, y), p.at(g + U, y)
        rect(c, a[0], p.frame[1], b[0], a[1], tint(TINT[name], 0.9), None)
        c.segment(a, b, color=TINT[name], width=2.2)
        for e in (a, b):
            c.segment((e[0], e[1] - 0.15), (e[0], e[1] + 0.15), color=TINT[name], width=1.6)
        c.point(p.at(g, y), color=TINT[name], r=2.8)
        words(c, 0.2, a[1], NAME[name], TINT[name], pos="right")
        words(c, b[0] + 0.15, b[1], rf"$-${-g:.1f} $\pm$ 1.8", pos="right")


@figure("b2-03-long-wait-low-fall", size=(FULL, 2.7), kind="energy-profile",
        alt="Two hills between the same two ends. ATP with a partner stands high on the left, the products low on the right. The hill without an enzyme is high and dashed, the one "
            "with the enzyme is low. A red arrow measures the hill, a green one the fall between the ends.")
def hill(c):
    page(c, FULL, 2.7)
    x0, x1, high, low = 2.9, 10.4, 2.9, 1.5
    mid = (x0 + x1) / 2

    def way(top):
        pts = []
        for k in range(121):
            t = k / 120
            s = t * t * (3 - 2 * t)
            pts.append((x0 + t * (x1 - x0), high + (low - high) * s + (top - (high + low) / 2) * math.exp(-((t - 0.5) / 0.13) ** 2) * (1 - (2 * t - 1) ** 8)))
        return pts

    c.arrow((0.7, 0.7), (0.7, 6.3), color=INK, width=0.8)
    words(c, 0.85, 6.4, "Gibbs energy", pos="right")
    c.segment((x0 - 1.7, high), (x0, high), color=INK, width=2.0)
    c.segment((x1, low), (x1 + 1.7, low), color=INK, width=2.0)
    c.path(way(6.0), color=GREY, width=1.4, dash="dashed")
    c.path(way(3.9), color=RIGHT, width=1.8)
    atp(c, x0 - 1.25, high + 0.5, 0.3, "")
    words(c, x0 - 0.85, high + 0.45, "and partner", pos="right")
    adp(c, x1 + 0.5, low + 0.5, 0.3, "")
    phosphate(c, x1 + 1.05, low + 0.45, 0.09, "")
    words(c, x1 + 1.2, low + 0.45, "on partner", pos="right")
    c.segment((x1, high), (x1 + 0.9, high), color=GREY, width=0.7, dash="dashed")
    c.arrow((x1 + 0.2, high), (x1 + 0.2, low), color=GIBBS, width=1.8)
    words(c, x1 + 0.35, high + 0.3, "the fall: how far", GIBBS)
    c.segment((x0, high), (mid, high), color=GREY, width=0.7, dash="dashed")
    c.arrow((mid, high), (mid, 5.93), color=HEAT, width=1.4)
    words(c, mid + 0.9, 5.9, "without an enzyme: it waits", GREY, pos="right")
    words(c, mid + 0.95, 3.95, "with the enzyme", RIGHT, pos="right")
    words(c, mid - 1.0, 5.0, "the hill: how fast", HEAT, pos="left")
    c.arrow((x0 - 1.7, 0.75), (x1 + 1.7, 0.75), color=GREY, width=0.8)
    words(c, mid, 0.42, "way of the reaction", GREY)
