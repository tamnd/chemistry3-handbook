"""I1, Chapter 11, Section 11.5. Typhoid in two cities, the by-products, four limits and the chloride ion."""

import random

from _i1_11 import BLUE, FULL, GOLD, GREY, HUE, MARK, MILWAUKEE, PITTSBURGH, RED, SMALL, YEARS, el, frame, label, math, np, page, text, tint

from chb.figlib import figure

SAND = "#92400E"


@figure("i1-11-typhoid-and-the-year", size=(FULL, 3.1), kind="graph",
        alt="Deaths from typhoid for each 100,000 people and year, 1900 to 1931. Pittsburgh: about 100 until 1907, then 22 in 1909 after the sand filter of 1908, 30 in 1910 when chlorine began, 8 in 1920 "
            "and 1 in 1931. Milwaukee, without a filter: below 20, a jump to 40 in 1910 when chlorine began, 13 in 1916, 5 in 1920 and 0 in 1931.")
def typhoid(c):
    page(c, FULL, 3.1)
    for x0, name, v, marks in ((0.95, "Pittsburgh", PITTSBURGH, ((1908, "filter", SAND), (1910, "chlorine", MARK))), (7.7, "Milwaukee", MILWAUKEE, ((1910, "chlorine", MARK),))):
        f = frame(c, (1900, 1931), (0, 120), (x0, 1.0, x0 + 5.4, 6.5))
        f.axes("", "", xticks=[1900, 1910, 1920, 1930], yticks=[0, 20, 40, 60, 80, 100, 120])
        text(c, x0 + 3.9, 7.0, name)
        for k, (t, words, col) in enumerate(marks):
            c.segment(f(t, 0), f(t, 116), color=col, width=1.1, dash="dashed")
            label(c, f(t, 0)[0] + 0.1 if words == "chlorine" else f(t, 0)[0] - 0.1, f(0, 110 - 12 * k)[1] if words == "chlorine" else 6.6, words, col, "right" if words == "chlorine" else "left")
        f.curve((list(YEARS), list(v)), color=RED, width=1.6)
        for t, h in zip(YEARS, v, strict=True):
            c.circle(tuple(f(t, h)), 0.055, color=RED, fill=RED)
        for t, dx, dy in ((1907, -0.4, 0.05), (1909, 0.0, -0.33), (1910, 0.42, 0.2), (1920, 0.05, 0.32)) if name == "Pittsburgh" else ((1909, -0.25, 0.25), (1910, 0.35, 0.05), (1916, 0.1, 0.3), (1920, 0.1, 0.32)):
            label(c, *(f(t, v[t - 1900]) + np.array([dx, dy])), str(v[t - 1900]), "ink", "center")
    label(c, 0.05, 7.55, "deaths for each 100,000 people", "muted")
    label(c, 13.3, 0.25, "year", "ink", "left")


def acid(c, x, y, k=1.0):
    """A molecule of HClO, laid flat."""
    c.segment((x, y), (x + 0.62 * k, y + 0.12 * k), width=1.3)
    c.segment((x, y), (x - 0.2 * k, y + 0.45 * k), width=1.3)
    el.atom(c, (x + 0.62 * k, y + 0.12 * k), "Cl", 0.32 * k)
    el.atom(c, (x - 0.2 * k, y + 0.45 * k), "H", 0.17 * k, "none")
    el.atom(c, (x, y), "O", 0.26 * k)


@figure("i1-11-by-products", size=(FULL, 2.75), kind="particles",
        alt="One small molecule, hypochlorous acid, goes two ways. Above, it meets a germ: its wall has holes, and the germ is dead. Below, it meets brown matter from old leaves: small molecules with "
            "chlorine on carbon come off, the by-products.")
def by_products(c):
    page(c, FULL, 2.75)
    acid(c, 1.15, 3.45, 1.25)
    label(c, 1.4, 2.6, "hypochlorous", "ink", "center")
    label(c, 1.4, 2.2, "acid", "ink", "center")
    c.arrow((2.6, 4.05), (4.0, 5.1), color=MARK, width=1.6)
    c.arrow((2.6, 3.2), (4.0, 2.2), color=GOLD, width=1.6)
    # the germ, whole and with holes
    for x, hurt in ((5.6, False), (10.2, True)):
        t = np.linspace(0, 2 * math.pi, 73)
        ring = [(x + (0.75 if math.cos(a) > 0 else -0.75) + 0.6 * math.cos(a), 5.2 + 0.6 * math.sin(a)) for a in t]
        c.path(ring, closed=True, color=None, fill=tint("#15803D", 0.75 if not hurt else 0.88))
        if hurt:
            for a, b in ((3, 14), (18, 31), (35, 47), (51, 70)):
                c.path(ring[a:b], color="#15803D", width=2.0)
        else:
            c.path(ring, closed=True, color="#15803D", width=2.0)
        pts = [(x - 0.8 + 0.1 * i, 5.2 + 0.2 * math.sin(1.3 * i)) for i in range(17)]
        for a, b in ((0, 17),) if not hurt else ((0, 5), (7, 11), (13, 17)):
            c.path(pts[a:b], color="#14532D", width=1.0)
    c.arrow((7.35, 5.2), (8.4, 5.2), color="ink", width=1.2)
    label(c, 5.6, 4.3, "a germ", "#15803D", "center")
    label(c, 10.2, 4.3, "it takes electrons at many places", "#15803D", "center")
    # the brown matter
    rng = random.Random(4)
    for x, n in ((5.4, 7), (9.25, 5)):
        for i in range(n):
            a, y = x - 0.95 + 0.3 * i, 1.75 + 0.35 * rng.uniform(-1, 1)
            c.path([(a + 0.24 * math.cos(math.radians(60 * j + 30)), y + 0.24 * math.sin(math.radians(60 * j + 30))) for j in range(6)], closed=True, color=SAND, width=1.1, fill=tint(SAND, 0.7))
            c.segment((a + 0.2, y + 0.12), (a + 0.42, 1.95 if i % 2 else 1.5), color=SAND, width=1.1)
    c.arrow((7.0, 1.75), (7.9, 1.75), color="ink", width=1.2)
    for x, y in ((11.2, 1.95), (12.65, 1.45)):
        for k, a in enumerate((0, 120, 240)):
            p = (x + 0.42 * math.cos(math.radians(a + 20)), y + 0.42 * math.sin(math.radians(a + 20)))
            c.segment((x, y), p, width=1.0)
            el.atom(c, p, "Cl", 0.23, "none")
        c.segment((x, y), (x + 0.12, y + 0.38), width=1.0)
        el.atom(c, (x + 0.14, y + 0.42), "H", 0.12, "none")
        el.atom(c, (x, y), "C", 0.19, "none")
    label(c, 5.4, 0.62, "brown matter from old leaves", SAND, "center")
    label(c, 11.7, 0.62, "by-products: chlorine on carbon", RED, "center")


@figure("i1-11-scale-of-limits", size=(5.03, 1.85), kind="graph",
        alt="A scale from 0.01 to 10 milligrams in one litre, with a factor of ten for each step. The limits: five haloacetic acids 0.060, trihalomethanes 0.080, chlorine 4.0 and fluoride 4.0.")
def limits(c):
    page(c, 5.03, 1.85)
    u = lambda v: 1.0 + 3.6 * (math.log10(v) + 2)
    y = 1.35
    c.segment((u(0.01), y), (u(10), y), width=1.2)
    for e in range(-2, 2):
        for m in range(1, 10):
            v = m * 10 ** e
            if v <= 10:
                h = 0.16 if m == 1 else 0.08
                c.segment((u(v), y - h), (u(v), y + h), width=0.6)
        label(c, u(10 ** e), y - 0.45, {-2: "0.01", -1: "0.1", 0: "1", 1: "10"}[e], "ink", "center")
    label(c, u(10), 0.25, "mg in one litre", "ink", "left")
    for v, h, words, col, side in ((0.060, 2.95, "five haloacetic acids, 0.060", RED, "left"), (0.080, 2.95, "trihalomethanes, 0.080", RED, "right"),
                                   (4.0, 2.95, "chlorine, 4.0", MARK, "left"), (4.0, 2.95, "fluoride, 4.0", HUE["F"], "right")):
        c.segment((u(v), y), (u(v), h + 0.15), color=col, width=0.9)
        c.circle((u(v), y), 0.1, color=col, fill=col)
        label(c, u(v) + (0.12 if side == "right" else -0.12), h, words, col, side)
    c.arrow((u(0.085), 3.95), (u(3.8), 3.95), color=GOLD, width=1.0)
    label(c, (u(0.08) + u(4)) / 2, 4.25, "50 times more", GOLD, "center")


@figure("i1-11-misconception-chlorine-in-salt", size=(5.03, 2.6), kind="particles",
        alt="Left, crossed out: a white crystal of salt with pairs of chlorine atoms hidden in it. Right: a layer of the crystal, sodium and chloride ions in turn. Each chloride ion has 18 electrons.")
def chlorine_in_salt(c):
    page(c, 5.03, 2.6)
    text(c, 2.7, 6.2, "wrong")
    text(c, 9.3, 6.2, "right")
    c.segment((5.6, 0.4), (5.6, 6.3), color="muted", width=0.5)
    x0, y0, s, d = 0.7, 1.3, 3.2, 0.85
    c.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], color="ink", width=0.9, fill="#F4F6F8")
    c.polygon([(x0, y0 + s), (x0 + d, y0 + s + d), (x0 + s + d, y0 + s + d), (x0 + s, y0 + s)], color="ink", width=0.9, fill="#E5E9EE")
    c.polygon([(x0 + s, y0), (x0 + s + d, y0 + d), (x0 + s + d, y0 + s + d), (x0 + s, y0 + s)], color="ink", width=0.9, fill="#D3D9E0")
    for x, y, a in ((1.4, 3.7, 20), (2.9, 3.4, -50), (1.7, 2.1, 70), (3.1, 1.95, 5)):
        t = math.radians(a)
        for g in (-1, 1):
            el.atom(c, (x + g * 0.24 * math.cos(t), y + g * 0.24 * math.sin(t)), "Cl", 0.29, "none")
    c.segment((0.5, 1.0), (5.0, 5.5), color=RED, width=1.6)
    c.segment((0.5, 5.5), (5.0, 1.0), color=RED, width=1.6)
    label(c, 2.7, 0.5, "molecules of the gas in the salt", "ink", "center")
    a = 1.13
    for i in range(5):
        for j in range(4):
            na = (i + j) % 2 == 1
            el.atom(c, (7.05 + a * i, 1.75 + a * j), "Na" if na else "Cl", 0.4 if na else 0.72, "symbol", charge=1 if na else -1, size=SMALL)
    label(c, 9.3, 0.5, "ions: each chloride has 18 electrons", "ink", "center")


CITY_A = (60, 57, 52, 48, 43, 39, 34, 31, 28, 25, 23, 21)
CITY_B = (64, 60, 56, 51, 46, 43, 30, 24, 19, 15, 12, 10)


@figure("i1-11-check-two-lines", size=(4.77, 2.6), kind="graph",
        alt="Deaths in two invented cities over twelve years. City A falls evenly from 60 to 21. City B falls in the same way from 64 to 43 in year 6, when chlorine begins, and then faster: 30, 24, 19, 15, 12, 10.")
def two_lines(c):
    page(c, 4.77, 2.6)
    f = frame(c, (0, 12), (0, 70), (1.2, 1.0, 10.6, 5.6))
    f.axes("", "", xticks=list(range(1, 13)), yticks=[0, 20, 40, 60])
    c.segment(f(6, 0), f(6, 70), color=MARK, width=1.1, dash="dashed")
    label(c, f(6, 0)[0], 5.85, "B begins with chlorine", MARK, "center")
    for name, v, col in (("A", CITY_A, GREY), ("B", CITY_B, BLUE)):
        f.curve((list(range(1, 13)), list(v)), color=col, width=1.6)
        for t, h in enumerate(v, 1):
            c.circle(tuple(f(t, h)), 0.07, color=col, fill=col)
        label(c, f(12, 0)[0] + 0.25, f(0, v[-1])[1], f"city {name}", col)
    label(c, 0.1, 6.3, "deaths", "muted")
    label(c, 10.9, 0.25, "year", "ink", "left")
