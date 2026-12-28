"""Shared by the figures of E4 Chapter 13: the stores and flows of carbon, the reaction that turns round, the brake with one store, and things that several figures draw.

    STORE["sea"]                 billion tonnes of carbon, from data/E4/carbon-stores
    FLOW["strongest-91"]         a row of data/E4/carbon-flows with value, plus_minus, low, high, unit
    pressure(700)                bar of carbon dioxide over calcite, quartz and wollastonite at 700 K, from data/E4/turning-reaction
    push(1.05, 5, 1e5)           the store of air and sea, over its old size, 100,000 years after a push of 5 percent with a brake of the strength 5
    remains(1000)                share of a burst of 1000 billion tonnes that is left in the air after 1000 years, from the fit of kaufhold2025

The drawing helpers are those of Chapter 9 (_e4_wea). A measured point is a filled dot, an invented one an open ring, a computed one a small square.
"""

import math

from _e4_wea import (AIR, BACK, BIO, BLUE, CALC, CLAY, FILL, FULL, GREY, LINE, MAIN, MARK, METAL, OLIV, PLAG, PULL, QUARTZ, RIGHT, W, WRONG, arrow, card, cloud,  # noqa: F401
                     cross, curve, dot, drop, figure, grid, hook, line, mark, page, panel, plot, powers, rect, ring, says, soft, table, tint, words)
from _e4_ppm import MELT  # noqa: F401

COAL, CARBON, SAND = "#3F3F46", "#27272A", "#D6B370"
C_IN_CO2 = 12.011 / 44.009                             # tonnes of carbon in a tonne of carbon dioxide

STORE = {r["store"]: float(r["low"]) for r in table("stores.csv", "carbon-stores")}
SEVEN = ("carbonate-rock", "kerogen", "sea", "fossil-fuels", "land-life", "air", "water-life")
ALL = sum(STORE[s] for s in SEVEN)
ROCK = STORE["carbonate-rock"] + STORE["kerogen"]
AIR_AND_SEA = STORE["air"] + STORE["sea"]
FLOW = {r["flow"]: {k: (float(v) if v != "-" else None) if k in ("value", "plus_minus", "low", "high") else v for k, v in r.items()} for r in table("flows.csv", "carbon-flows")}
assert round(ALL) == 75045251 and round(1e4 * ROCK / ALL) == 9994 and AIR_AND_SEA == 39120

GIBBS = [{k: float(v) for k, v in r.items()} for r in table("gibbs.csv", "turning-reaction")]
R = 8.314462618e-3


def free(T):
    """The Gibbs energy of CaSiO3 + CO2 -> CaCO3 + SiO2 in kJ/mol at T (in K) and 1 bar, on a straight line between two rows of the table."""
    g = [(r["T_K"], r["calcite"] + r["quartz"] - r["wollastonite"] - r["CO2"]) for r in GIBBS]
    for (t0, g0), (t1, g1) in zip(g, g[1:]):
        if t0 <= T <= t1:
            return g0 + (g1 - g0) * (T - t0) / (t1 - t0)
    raise ValueError(T)


def pressure(T):
    """Bar of carbon dioxide over the three solids, as an ideal gas."""
    return math.exp(free(T) / (R * T))


assert round(free(298.15), 1) == -41.4 and [round(pressure(T), k) for T, k in ((500, 3), (600, 2), (700, 1), (800, 0))] == [0.112, 3.75, 43.8, 268]
TURN = next(t / 100 for t in range(50000, 60000) if free(t / 100) >= 0)
assert round(TURN - 273.15) == 285

GIVE = FLOW["volcanoes-in-the-model"]["value"]         # billion tonnes of carbon a year


def push(c, n, t, steps=2000):
    """dC/dt = V (1 - C^n), with C over its old size, in t years, by steps of the fourth order."""
    h = t / steps
    f = lambda c: GIVE / AIR_AND_SEA * (1 - c**n)  # noqa: E731
    for _ in range(steps):
        a = f(c)
        b = f(c + h / 2 * a)
        d = f(c + h / 2 * b)
        e = f(c + h * d)
        c += h / 6 * (a + 2 * b + 2 * d + e)
    return c


assert round((push(1.05, 5, 1e5) - 1) / 0.05, 3) == 0.366 and push(1.05, 0, 1e6) == 1.05

FIT = {k: float(v) for k, v in table("decay.csv", "carbon-flows")[0].items()}


def remains(t):
    return sum(FIT[f"A{k}"] * math.exp(-t / FIT[f"tau{k}"]) for k in (1, 2, 3))


assert [round(remains(t), 3) for t in (0, 100, 1000, 1e4, 1e5)] == [0.39, 0.337, 0.159, 0.107, 0.044]


# ------------------------------------------------------------------------------------------ things that several figures draw
def atom(c, x, y, r=0.1, colour=CARBON):
    """An atom of carbon, or a crowd of them: a dark dot."""
    c.circle((x, y), r, fill=colour, color=colour, width=0.5, layer=MARK)


def volcano(c, x, y, w=2.4, h=1.7, smoke=True):
    """A volcano with its foot in the middle at (x, y)."""
    c.path([(x - w / 2, y), (x - 0.16 * w, y + 0.8 * h), (x - 0.09 * w, y + h), (x + 0.09 * w, y + h), (x + 0.17 * w, y + 0.8 * h), (x + w / 2, y)], closed=True, color=LINE, width=1.1,
           fill=tint(BIO, 0.45), layer=MAIN)
    c.path([(x - 0.035 * w, y), (x - 0.03 * w, y + h), (x + 0.03 * w, y + h), (x + 0.035 * w, y)], closed=True, color=None, width=0, fill=MELT, layer=MAIN)
    if smoke:
        for dx, dy, r in ((0.05, 0.28, 0.2), (0.25, 0.6, 0.28), (0.62, 0.85, 0.34)):
            c.circle((x + dx, y + h + dy), r, fill=tint(AIR, 0.6), color=None, width=0, layer=FILL)


def shell(c, x, y, r=0.3, colour=CALC, turn=0.0):
    """A small shell with five ribs."""
    pts = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(0, 181, 15)]
    cs, sn = math.cos(turn), math.sin(turn)
    put = lambda u, v: (x + r * (u * cs - v * sn), y + r * (u * sn + v * cs))  # noqa: E731
    c.path([put(u, v) for u, v in pts] + [put(-0.25, -0.35), put(0.25, -0.35)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.6), layer=MARK)
    for a in (30, 60, 90, 120, 150):
        c.segment(put(0, -0.3), put(0.9 * math.cos(math.radians(a)), 0.9 * math.sin(math.radians(a))), color=colour, width=0.7, layer=MARK)


def tree(c, x, y, h=1.0):
    c.segment((x, y), (x, y + 0.5 * h), color=BIO, width=2.4)
    for dx, dy, r in ((-0.2, 0.62, 0.24), (0.2, 0.62, 0.24), (0, 0.85, 0.26)):
        c.circle((x + dx * h, y + dy * h), r * h, fill=tint(OLIV, 0.3), color=None, width=0, layer=MAIN)
