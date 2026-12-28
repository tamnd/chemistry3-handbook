"""E3, Chapter 3: the home lab, five figures for problems and answers, and the summary."""

import csv
from pathlib import Path

from _e3_03 import (BAR, BAR_LIGHT, BENT, DULL, FAT, FAT_LIGHT, FULL, GREY, HOT, INK, STRAIGHT, TRANS, WATER, Plot, card, figure, fork, head, np, page, rect, tint, words)

OCHRE, VIOLET = "#B45309", "#7C3AED"


def cup(c, x, y, fill, w=0.95, h=1.15):
    c.polygon([(x - 0.36 * w, y + 0.06), (x + 0.36 * w, y + 0.06), (x + 0.42 * w, y + 0.42), (x - 0.42 * w, y + 0.42)], fill=fill, color=None)
    c.path([(x - w / 2, y + h), (x - 0.36 * w, y), (x + 0.36 * w, y), (x + w / 2, y + h)], color=INK, width=1.6)


def bowl(c, x, y, w):
    c.polygon([(x - 0.47 * w, y + 0.95), (x - 0.38 * w, y + 0.04), (x + 0.38 * w, y + 0.04), (x + 0.47 * w, y + 0.95)], fill=tint(WATER, 0.8), color=None)
    c.path([(x - w / 2, y + 1.2), (x - 0.39 * w, y), (x + 0.39 * w, y), (x + w / 2, y + 1.2)], color=GREY, width=1.8)


@figure("e3-03-lab-two-coolings", size=(FULL, 3.0), kind="drawing",
        alt="Three pictures. First, two cups A and B with chocolate stand in a bowl of warm water, at most 50 degrees, until both are soft. "
            "Second, cup A stands on the table, and cup B stays in the bowl; when the water is at 32 degrees, a crushed grain of the old bar goes in. Third, the next day, two pieces lie side by side, A and B, each in a bag.")
def lab(c):
    page(c, FULL, 3.0)
    for x, said in ((0.1, "1  both get soft"), (4.6, "2  two ways to cool"), (9.1, "3  the next day")):
        card(c, x, 0.1, x + 4.25, 6.4, "muted")
        words(c, x + 2.12, 6.9, said)
    bowl(c, 2.22, 1.7, 3.7)
    for x, name in ((1.5, "A"), (2.95, "B")):
        cup(c, x, 1.95, BAR)
        words(c, x, 3.6, name)
    words(c, 2.22, 0.95, "water, at most 50 °C", color=WATER)
    c.segment((4.8, 1.65), (6.2, 1.65), color=GREY, width=1.6)
    cup(c, 5.5, 1.7, BAR)
    words(c, 5.5, 3.6, "A")
    words(c, 5.5, 0.95, "table", color=GREY)
    bowl(c, 7.6, 1.7, 2.1)
    cup(c, 7.6, 1.95, BAR)
    words(c, 7.0, 3.6, "B")
    for k in range(4):
        c.circle((7.62 + 0.09 * (k % 2), 3.5 + 0.13 * k), 0.05, color=None, fill=BAR)
    c.arrow((7.65, 4.6), (7.65, 4.05), color=OCHRE, width=1.3)
    words(c, 6.75, 5.15, "a crushed grain", color=OCHRE)
    words(c, 7.45, 0.95, "32 °C", color=WATER)
    for x, name in ((10.15, "A"), (12.25, "B")):
        c.rounded_rect(x - 0.85, 1.8, x + 0.85, 4.4, 0.15, color=GREY, fill="white", width=1.2)
        c.polygon([(x - 0.5, 2.3), (x + 0.5, 2.3), (x + 0.5, 3.6), (x - 0.5, 3.6)], fill="#8D7B70", color=None)
        words(c, x, 2.95, "?", color="white")
        words(c, x, 4.95, name)
    words(c, 11.22, 0.95, "shine, snap, melting", color=GREY)


@figure("e3-03-data-two-histories", size=(FULL, 2.9), kind="graph",
        alt="Four pairs of bars, the heat in joules that melts one gram of cocoa butter. With no rest, held at 0, 5, 15 and 25 degrees: 89, 96, 102 and 55. Rested for 40 hours at 26 degrees: 140, 148, 134 and 130. "
            "Below the bars stand the crystals: alpha, then beta prime, then beta for the first, and beta each time for the second.")
def histories(c):
    page(c, FULL, 2.9)
    with open(Path(__file__).resolve().parents[2] / "data/E3/cocoa-butter-cooling/extract/cooling.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    p = Plot(c, (1.4, 1.75, 13.0, 6.1), (0, 4), (0, 165))
    p.axes((), (0, 50, 100, 150), "", "heat to melt (J/g)")
    short = {"alpha": "α", "alpha + (beta2 prime)": "α, β′", "(alpha) + beta2 prime": "β′, α", "beta1 prime + beta2": "β′, β", "beta2": "β"}
    for j, (kind, ink) in enumerate((("not tempered", VIOLET), ("tempered", OCHRE))):
        for k, r in enumerate(r for r in rows if r["treatment"] == kind):
            y, s, x = float(r["heat_J_per_g"]), float(r["heat_sd"]), k + 0.14 + 0.37 * j
            rect(c, p.u(x), p.v(0), p.u(x + 0.34), p.v(y), tint(ink, 0.55), ink, 1.0)
            c.segment((p.u(x + 0.17), p.v(y - s)), (p.u(x + 0.17), p.v(y + s)), color=INK, width=1.0)
            for e in (y - s, y + s):
                c.segment((p.u(x + 0.13), p.v(e)), (p.u(x + 0.21), p.v(e)), color=INK, width=1.0)
            words(c, p.u(x + 0.17), 1.3, short[r["forms"]], color=ink)
            if j == 0:
                words(c, p.u(k + 0.5), 0.55, f"{r['hold_C']} °C")
    words(c, 5.6, 6.85, "no rest", color=VIOLET)
    words(c, 10.2, 6.85, "rested for 40 hours at 26 °C", color=OCHRE)


@figure("e3-03-problem-two-fats", size=(FULL, 2.7), kind="graph",
        alt="The solid share of two fats at 20, 25, 30, 35 and 40 degrees. P has 75, 65, 40, 2 and 0 percent. Q has 85, 80, 70, 45 and 5 percent.")
def two_fats(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.6, 1.25, 12.6, 5.9), (18, 42), (0, 100))
    p.axes((20, 25, 30, 35, 40), (0, 25, 50, 75, 100), "temperature (°C)", r"solid share (\%)")
    for name, ink, ys, at in (("P", BAR, (75, 65, 40, 2, 0), (27.0, 50)), ("Q", OCHRE, (85, 80, 70, 45, 5), (33.8, 63))):
        t = (20, 25, 30, 35, 40)
        p.points(t, ys, ink, 1.8)
        p.dots(t, ys, 2.6, ink, hollow=True)
        p.text(*at, name, ink)


@figure("e3-03-problem-old-crystals", size=(FULL, 2.7), kind="graph",
        alt="A path of temperature against time. It begins with a solid bar at 20 degrees, goes up to 35 degrees and waits, falls to 27 degrees, goes up to 31.5 degrees and falls slowly to 18 degrees. "
            "Dotted lines mark the melting points of form IV, 27.5 degrees, form V, 33.8 degrees, and form VI, 36.3 degrees.")
def old(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.5, 0.95, 11.4, 6.0), (0, 100), (14, 42))
    p.axes((), (20, 30, 40), "time (not to scale)", "temperature (°C)")
    for t, name, ink in ((27.5, "IV", VIOLET), (33.8, "V", OCHRE), (36.3, "VI", HOT)):
        p.level(t, 0, 100, ink, 0.9, "dotted")
        p.text(101, t + (0.4 if name == "VI" else -0.2), f"{name} melts", ink, "right")
    p.points([0, 14, 34, 44, 56, 63, 80, 100], [20, 35, 35, 27, 27, 31.5, 31.5, 18], INK, 2.4)


@figure("e3-03-problem-three-powders", size=(FULL, 2.9), kind="spectrum",
        alt="Three lines of X-ray strength against the angle from 1 to 3 degrees, one above the other. Powder 1 has one peak at 1.96 degrees. Powder 2 has a tall peak at 1.38 and a small one at 2.75 degrees. Powder 3 has three peaks, at 1.38, 1.96 and 2.75 degrees.")
def powders(c):
    page(c, FULL, 2.9)
    p = Plot(c, (0.9, 1.2, 13.0, 6.5), (1.0, 3.0), (0, 3.3))
    p.axes((1.0, 1.5, 2.0, 2.5, 3.0), (), r"angle $2\theta$ (degrees)", "strength of the X-rays")
    x = np.linspace(1.02, 3.0, 900)
    for k, (name, ink, peaks) in enumerate((("powder 1", VIOLET, ((1.96, 0.8),)), ("powder 2", OCHRE, ((1.38, 0.85), (2.75, 0.35))), ("powder 3", BAR, ((1.38, 0.45), (1.96, 0.45), (2.75, 0.2))))):
        y = 2.15 - 1.05 * k + 0.05 + sum(h * np.exp(-((x - m) / 0.03) ** 2) for m, h in peaks)
        p.points(x, y, ink, 1.8)
        p.text(1.06, 2.15 - 1.05 * k + 0.27, name, ink, "right")
        for m, h in peaks:
            p.text(m + 0.05, 2.15 - 1.05 * k + 0.02 + 0.75 * h + 0.06, f"{m:g}°", ink, "right")


@figure("e3-03-answer-count", size=(FULL, 2.4), kind="drawing",
        alt="Three rows with six fats each. Each fat is written with three letters. The middle letter is P in the first row, S in the second and O in the third. The outer pairs in the six columns are P P, S S, O O, P S, P O and S O.")
def answer(c):
    page(c, FULL, 2.4)
    inks = {"P": FAT, "S": BAR, "O": BENT}
    for i, m in enumerate("PSO"):
        for j, (a, b) in enumerate(("PP", "SS", "OO", "PS", "PO", "SO")):
            x, y = 2.35 + 1.85 * j, 4.6 - 1.6 * i
            card(c, x, y - 0.15, x + 1.65, y + 1.15, "muted")
            for k, s in enumerate((a, m, b)):
                words(c, x + 0.35 + 0.47 * k, y + 0.5, s, color=inks[s])
        words(c, 2.05, 5.1 - 1.6 * i, f"{m} in the middle", "left", inks[m])


@figure("e3-03-summary-packing", size=(FULL, 2.7), kind="drawing",
        alt="Four pictures joined by arrows. A fat molecule as a tuning fork; a stack of forks three chains thick; long crystals that lie close together; and a bar that broke with a clean edge.")
def summary(c):
    page(c, FULL, 2.7)
    fork(c, 1.3, 3.3, 1, 1.5, 0.2, 0.0, 3.0, kink=0.09)
    for j in range(3):
        for up, y in ((1, 3.95), (-1, 2.65)):
            fork(c, 4.1 + 0.62 * j + (0.09 if up < 0 else 0), y, up, 1.2, 0.13, 0.22 * up, 2.0)
    for j in range(7):
        shift = 0.5 if j % 2 else 0.0
        for a, b in ((0.0, 1.0 + shift), (1.05 + shift, 2.6)):
            rect(c, 7.1 + a, 1.6 + 0.48 * j, 7.1 + b, 2.02 + 0.48 * j, OCHRE, "white", 0.4)
    for x, y in ((10.9, 1.9), (12.25, 1.7)):
        rect(c, x, y, x + 1.1, y + 3.0, BAR, None)
        for k in range(3):
            rect(c, x + 0.12, y + 0.12 + 0.97 * k, x + 0.98, y + 0.94 + 0.97 * k, tint(BAR, 0.12), BAR_LIGHT, 0.7)
    for x in (2.45, 6.1, 10.0):
        c.arrow((x, 3.3), (x + 0.65, 3.3), color=INK, width=1.6)
    for x, said in ((1.3, "molecule"), (4.75, "stack"), (8.4, "crystals"), (12.1, "snap")):
        words(c, x, 0.7, said)
