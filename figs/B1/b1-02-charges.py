"""B1, Chapter 2: who carries a proton. Three rules, three groups at a pH, the protons of a cell, bottles, a balance and cups."""
import math

import numpy as np
from _b1 import MINUS, OILY, PLUS, STRUT, WATER, page, tint
from _b1_02 import CUT, arrow, bar, bond, ring, share, write
from _b1_numbers import BLOOD, BUFFER, CELL, CHAIN, NA
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

COLOURS = "real"
GREY, GLASS, POOL = "#6B7280", "#94A3B8", tint(WATER, 0.72)
CARBONIC = BUFFER["carbon dioxide in blood"]


def words(c, p, t, color="mutedtext", pos="center", gap=0, **kw):
    c.text(p, t if t.startswith("$") else STRUT + t, pos=pos, color=color, gap=gap, **kw)


def blood(base, gas):
    return CARBONIC + math.log10(base / gas)


def vessel(c, x, y, w, h, fill, part, foot=0.82, width=1.3):
    """A cup with the middle of its floor at (x, y), w wide at the top, filled to the given part of its height."""
    def half(t):
        return w / 2 * (foot + (1 - foot) * t)
    c.polygon([(x - half(0), y), (x + half(0), y), (x + half(part), y + part * h), (x - half(part), y + part * h)], fill=fill, color=None)
    c.segment((x - half(part), y + part * h), (x + half(part), y + part * h), color=GREY, width=0.6)
    c.path([(x - half(1), y + h), (x - half(0), y), (x + half(0), y), (x + half(1), y + h)], color=GLASS, width=width)


@figure("b1-02-three-rules-of-one", size=(FULL, 1.75), kind="particles",
        alt="Three frames with 22 groups each. At a pH one unit below the pKa, 20 groups carry a proton and 2 do not. At the pKa, 11 carry one and 11 "
            "do not. One unit above, 2 carry one and 20 do not.")
def rules(c):
    page(c, FULL, 1.75)
    w, step = 4.3, 4.53
    for k, (d, t, below) in enumerate(((-1, "one below", "10 with it, 1 without"), (0, "equal", "half and half"), (1, "one above", "1 with it, 10 without"))):
        x = 0.05 + k * step
        c.rounded_rect(x, 0.8, x + w, 3.6, 0.12, color="muted", width=0.7)
        n = round(22 * share(d, 0))
        assert n == (2, 11, 20)[k]
        tex = r"\mathrm{pH} = \mathrm{p}K_\mathrm{a}" + ("", " + 1", " - 1")[d]
        c.label((x + w / 2, 4.05), tex, pos="center")
        # without the proton first
        for i in range(22):
            p = (x + 0.38 + 0.354 * (i % 11), 2.75 - 1.05 * (i // 11))
            c.circle(p, 0.13, n=24, fill="#FFFFFF" if i < n else GREY, color=GREY, width=1.0)
            if i >= n:
                c.circle((p[0], p[1] + 0.27), 0.1, n=20, fill=PLUS, color=None)
        words(c, (x + w / 2, 0.35), below, "ink")


@figure("b1-02-check-form-at-ph", size=(0.9 * FULL, 1.75), kind="structure",
        alt="Three groups on an edge. A: COOH, pKa 4.3. B: NH3 plus, pKa 10.4. C: a ring of five with two nitrogen atoms that each carry a hydrogen, "
            "and a plus, pKa 6.5.")
def forms(c):
    page(c, 0.9 * FULL, 1.75)
    y = 2.65
    assert (round(CHAIN["Glu"], 1), round(CHAIN["Lys"], 1), round(CHAIN["His"], 1)) == (4.2, 10.4, 6.5)       # 4.25 is 4.3 in the text
    for k, (x, pka) in enumerate(((0.3, "4.3"), (4.2, "10.4"), (8.1, "6.5"))):
        t = np.linspace(-1.35, 1.35, 40)
        side = [(x + 0.55 + 0.12 * math.sin(3 * u + k), y + u) for u in t]
        c.polygon([(x, y - 1.35), *side, (x, y + 1.35)], fill=tint(GREY, 0.88), color=None, layer=BACK)
        c.path(side, color=GREY, width=1.1)
        words(c, (x + 0.25, y + 1.05), "ABC"[k], "ink")
        c.label((x + 1.8, 0.45), rf"\mathrm{{p}}K_\mathrm{{a}} = {pka}", pos="center")
        if k < 2:
            q = (x + 1.7, y)
            bond(c, (x + 0.55, y), q, cut=(0, CUT), width=1.2)
            write(c, q, ("COOH", "NH3+")[k])
        else:
            p = ring(x + 2.05, y, 5, 0.72, 180)
            bond(c, (x + 0.55, y), p[0], width=1.2)
            mid = (x + 2.05, y)
            bond(c, p[0], p[1], cut=(0, CUT), width=1.2)
            bond(c, p[1], p[2], cut=(CUT, 0), width=1.2)
            bond(c, p[2], p[3], 2, (0, CUT), width=1.2, middle=mid)
            bond(c, p[3], p[4], cut=(CUT, 0), width=1.2)
            bond(c, p[4], p[0], 2, width=1.2, middle=mid)
            write(c, p[1], "NH", True)
            write(c, p[3], "NH+")


@figure("b1-02-cell-buffer-count", size=(FULL, 2.35), kind="particles",
        alt="Three squares. The first holds 34 dots for the free protons at pH 7.2, the second 43 dots for pH 7.1. The third is larger and holds 50 dark "
            "and 450 pale dots. Each of its dots stands for 10,000 protons, so that is half a million to five million protons taken up.")
def count(c):
    page(c, FULL, 2.35)
    litres = CELL["inside"] * 1e-15
    free = [round(10 ** -p * litres * NA) for p in (7.2, 7.1)]
    taken = [q * 1e-3 * 0.1 * litres * NA for q in (10, 100)]
    assert free == [34, 43] and 5e5 < taken[0] < 6e5 and 5e6 < taken[1] < 6e6
    rng = np.random.default_rng(11)
    side, y = 3.0, 1.3
    for x, n, t in ((0.05, 34, "pH 7.2"), (3.55, 43, "pH 7.1")):
        c.rounded_rect(x, y, x + side, y + side, 0.1, fill=tint(WATER, 0.88), color="muted", width=0.7)
        put = []
        while len(put) < n:
            p = rng.uniform(0.2, side - 0.2, 2)
            if all(math.dist(p, q) > 0.24 for q in put):
                put.append(p)
                c.circle((x + p[0], y + p[1]), 0.07, n=16, fill=PLUS, color=None)
        words(c, (x + side / 2, 0.85), f"{n} free", "ink")
        words(c, (x + side / 2, 0.35), t)
    x, w, h = 7.45, 5.96, 4.4
    c.rounded_rect(x, y, x + w, y + h, 0.1, fill=tint(WATER, 0.88), color="muted", width=0.7)
    for i in range(500):
        p = (x + 0.23 + 0.229 * (i % 25), y + h - 0.23 - 0.2075 * (i // 25))
        c.circle(p, 0.06, n=12, fill=PLUS if i < 50 else tint(PLUS, 0.68), color=None)
    words(c, (x + w / 2, 0.85), "0.5 to 5 million taken up", "ink")
    words(c, (x + w / 2, 0.35), "one dot is 10,000 protons")
    arrow(c, (3.12, y + side / 2), (3.48, y + side / 2), GREY, 1.5)


def bottle(c, x, y, stopper):
    """A bottle 3.6 cm wide with its floor at y. Gives the corners of the liquid."""
    w, h, r = 3.6, 3.1, 0.55
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 2.5), (x - w / 2, y + 2.5)], fill=POOL, color=None)
    c.path([(x - r, y + h + 1.15), (x - r, y + h + 0.45), (x - w / 2, y + h - 0.1), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h - 0.1),
            (x + r, y + h + 0.45), (x + r, y + h + 1.15)], color=GLASS, width=1.6)
    if stopper:
        c.polygon([(x - r - 0.1, y + h + 1.3), (x + r + 0.1, y + h + 1.3), (x + r - 0.08, y + h + 0.75), (x - r + 0.08, y + h + 0.75)],
                  fill="#A8794B", color="#6B4A2B", width=0.8)


def base_dot(c, p):
    c.circle(p, 0.095, n=20, fill=tint(MINUS, 0.35), color=MINUS, width=0.6)


def gas_dot(c, p):
    c.circle(p, 0.115, n=20, fill="#374151", color="#111827", width=0.6)


@figure("b1-02-closed-and-open-bottle", size=(FULL, 2.6), kind="particles",
        alt="Two bottles with 55 dots of HCO3 minus each. Left, with a stopper: 8 dots of CO2 in the water, 3.2 mmol/L, pH 6.94. Right, without a "
            "stopper: 3 dots of CO2 in the water, 1.2 mmol/L, and five go out at the top, pH 7.36.")
def bottles(c):
    page(c, FULL, 2.6)
    base, y = BLOOD["HCO3-"] - 2, 1.1
    for x, shut, gas, ph in ((2.3, True, BLOOD["CO2"] + 2, "6.94"), (8.2, False, BLOOD["CO2"], "7.36")):
        assert f"{blood(base, gas):.2f}" == ph
        bottle(c, x, y, shut)
        n, m = round(base / 0.4), round(gas / 0.4)
        assert (n, m) == (55, 8 if shut else 3)
        spots = [(x - 1.58 + 0.351 * i, y + 0.2 + 0.31 * j) for j in range(8) for i in range(10)]
        order = np.random.default_rng(2).permutation(len(spots))
        for k in range(n):
            base_dot(c, spots[order[k]])
        for k in range(n, n + m):
            gas_dot(c, spots[order[k]])
        words(c, (x, 0.65), "closed" if shut else "open", "ink")
        c.label((x, 0.18), rf"\mathrm{{pH}}\ {ph}", pos="center")
        if not shut:
            for u, v in ((0.0, 3.35), (-0.2, 3.85), (0.22, 4.2), (-0.35, 4.85), (0.4, 5.1)):
                gas_dot(c, (x + u, y + v))
            arrow(c, (x + 0.95, y + 3.75), (x + 0.95, y + 4.85), GREY, 1.5)
    x = 10.75
    base_dot(c, (x, 3.7))
    c.label((x + 0.2, 3.7), r"\mathrm{HCO_3^-}", pos="right", gap=2)
    gas_dot(c, (x, 3.05))
    c.label((x + 0.2, 3.05), r"\mathrm{CO_2}", pos="right", gap=2)
    words(c, (x - 0.12, 2.4), "one dot is", pos="right")
    words(c, (x - 0.12, 1.95), "0.4 mmol/L", pos="right")


@figure("b1-02-blood-two-ways", size=(FULL, 2.5), kind="drawing",
        alt="A balance. The left pan holds HCO3 minus, 24 mmol/L, and the word kidneys with hours and days. The right pan holds CO2, 1.2 mmol/L, and the "
            "word lungs with minutes. The pointer in the middle stands at pH 7.4 on a scale from 7.2 to 7.6.")
def balance(c):
    page(c, FULL, 2.5)
    mid, top, arm = 6.73, 4.1, 3.9
    c.segment((mid, 0.45), (mid, top), color=GREY, width=3.2)
    c.segment((mid - 1.0, 0.45), (mid + 1.0, 0.45), color=GREY, width=3.2)
    c.segment((mid - arm, top), (mid + arm, top), color="ink", width=2.4)
    # the dial: the pointer is upright at 7.4
    ph = blood(BLOOD["HCO3-"], BLOOD["CO2"])
    assert round(ph, 1) == 7.4
    r = 1.5

    def dial(p, q):
        a = math.radians(90 - 200 * (p - 7.4))
        return mid + q * math.cos(a), top + q * math.sin(a)
    c.path([dial(p, r) for p in np.linspace(7.2, 7.6, 50)], color=GREY, width=1.0)
    for p in (7.2, 7.3, 7.4, 7.5, 7.6):
        c.segment(dial(p, r - 0.08), dial(p, r + 0.08), color=GREY, width=1.0)
        c.text(dial(p, r + 0.32), f"{p:.1f}", pos="center")
    arrow(c, (mid, top), dial(ph, r - 0.1), MINUS, 1.8)
    c.circle((mid, top), 0.13, n=24, fill="ink", color=None)
    for s, tex, n, who, when, colour in ((-1, r"\mathrm{HCO_3^-}", "24 mmol/L", "kidneys", "hours and days", MINUS),
                                         (1, r"\mathrm{CO_2}", "1.2 mmol/L", "lungs", "minutes", "#374151")):
        x = mid + s * arm
        for u in (-1.25, 1.25):
            c.segment((x, top), (x + u, 1.9), color=GREY, width=0.8)
        c.segment((x - 1.45, 1.9), (x + 1.45, 1.9), color="ink", width=1.8)
        c.rounded_rect(x - 1.05, 1.96, x + 1.05, 3.0, 0.08, fill=tint(colour, 0.85), color=colour, width=0.9)
        c.label((x, 2.72), tex, pos="center")
        words(c, (x, 2.25), n, "ink")
        words(c, (x, 1.45), who, "ink")
        words(c, (x, 1.0), when)


@figure("b1-02-check-more-co2", size=(0.8 * FULL, 1.45), kind="graph",
        alt="Two rows of bars on one scale. Before: HCO3 minus 24 mmol/L and CO2 1.2 mmol/L. Now: HCO3 minus 24 mmol/L and CO2 1.5 mmol/L.")
def more(c):
    page(c, 0.8 * FULL, 1.45)
    k, x0 = 0.262, 1.5
    c.label((x0 + 12 * k, 3.3), r"\mathrm{HCO_3^-}", pos="center")
    c.label((x0 + 26.5 * k + 0.45, 3.3), r"\mathrm{CO_2}", pos="center")
    for y, t, gas in ((2.2, "before", BLOOD["CO2"]), (1.05, "now", 1.5)):
        words(c, (x0 - 0.2, y), t, "ink", "left")
        bar(c, x0, y - 0.36, 24 * k, 0.72, MINUS, tint(MINUS, 0.72), 0.8)
        words(c, (x0 + 12 * k, y), "24", "ink")
        bar(c, x0 + 24 * k + 0.3, y - 0.36, gas * k, 0.72, "#111827", "#4B5563", 0.8)
        words(c, (x0 + 24 * k + 0.3 + gas * k + 0.15, y), f"{gas}", "ink", "right")
    words(c, (x0 + 13 * k, 0.28), "mmol/L")


@figure("b1-02-problem-four-cups", size=(0.95 * FULL, 1.8), kind="drawing",
        alt="Four equal cups. A: water. B: phosphate 10 mmol/L, pH 7.4. C: phosphate 50 mmol/L, pH 7.4. D: phosphate 50 mmol/L, pH 9.2.")
def four(c):
    page(c, 0.95 * FULL, 1.8)
    for k, (a, b) in enumerate((("water", "pH 7.4"), ("10 mmol/L", "pH 7.4"), ("50 mmol/L", "pH 7.4"), ("50 mmol/L", "pH 9.2"))):
        x = 1.65 + 3.17 * k
        n = (0, 10, 50, 50)[k]
        vessel(c, x, 1.35, 2.3, 2.45, POOL, 0.8)
        rng, put = np.random.default_rng(k + 1), []
        while len(put) < n:
            p = (rng.uniform(-0.9, 0.9), rng.uniform(0.14, 1.82))
            if all(math.dist(p, q) > 0.16 for q in put):
                put.append(p)
                c.circle((x + p[0], 1.35 + p[1]), 0.065, n=14, fill=OILY, color=None)
        words(c, (x, 4.2), "ABCD"[k], "ink")
        words(c, (x, 0.85), a, "ink")
        words(c, (x, 0.35), b, "ink")


PURPLE, MIX, PINK = "#6A73B8", "#B463A4", "#E2568B"


@figure("b1-02-lab-row-of-cups", size=(FULL, 2.95), kind="drawing",
        alt="Two rows of three cups on white paper. Above, the water: W1 is blue and violet, W2 is between violet and pink with drops falling into it, W3 "
            "is pink. Below, the milk: M1 is pale violet, M2 is between with drops, and M3 is pale pink.")
def cups(c):
    page(c, FULL, 2.95)
    for y, letter, pale in ((4.1, "W", 0.0), (0.65, "M", 0.62)):
        words(c, (0.2, y + 1.1), "water" if letter == "W" else "milk", "ink", "right")
        for k, colour in enumerate((PURPLE, MIX, PINK)):
            x = 3.5 + 3.7 * k
            vessel(c, x, y, 2.5, 2.3, tint(colour, pale) if pale else colour, 0.68)
            words(c, (x, y - 0.35), f"{letter}{k + 1}, " + ("juice only", "with drops", "with 5 mL" if letter == "W" else "with 10 mL")[k], "ink")
            if k == 1:
                for v in (1.85, 2.25, 2.62):
                    disc_drop(c, x, y + v)


def disc_drop(c, x, y, r=0.09):
    a = np.linspace(math.radians(25), math.radians(-205), 24)
    c.polygon([(x, y + 2.3 * r)] + [(x + r * math.cos(t), y + r * math.sin(t)) for t in a], fill="#D7E3EE", color=GREY, width=0.7)
