"""Shared by the figures of T4, Chapter 12: small molecules with one and two carbon atoms, the ladder of oxidation numbers, the chains
of one chance and the accounts of one tonne. The equilibrium comes from _t4_numbers.py, for ideal gases, and an `assert` compares
each printed number of the chapter. The molecules are drawn as an idea: the kinds of atoms and the bonds are right, the sizes are not."""

import math

from _t4 import BACK, ENERGY, FILL, GONE, GREY, LABEL, LINE, MAIN, MARK, MASS, RIGHT, ROUND, WRONG, arrow, cross, diamond, dot, dotted_box, hook, page, says, stream, tint, tonne, unit, words
from _t4_06 import curve, flame, grains, mark, panel, plot, rect, tower
from _t4_numbers import ACETIC, BURN_METHANE, GAS, METHANOL, REACTION, constant, methanol, molar, root, standard, turning

from chb.figlib import FULL, elements, figure
from chb.figlib import particles as pt

METAL, WATER, NEWBOND, WAX, PETROL = "#9AA3AF", "#1864AB", "#E8710A", "#8A5A2B", "#0F6868"
CO_INK, CO2_INK, IODINE = "#0F6868", "#8F5B00", "#6D28D9"
GROUPS = (("C1", 1, 1, "#6B7280"), ("C2 to C4", 2, 4, "#1D4ED8"), ("C5 to C11", 5, 11, PETROL), ("C12 to C20", 12, 20, "#B45309"), ("above C20", 21, None, "#86198F"))


# ------------------------------------------------------------------------------------------ numbers of the chapter
def burn(gas):
    """The heat in kJ that one mole gives when it burns to carbon dioxide and water vapour."""
    h = {"CH4": 4, "CH3OH": 4, "CH2O": 2, "CO": 0, "CO2": 0}[gas]
    own = -108.70 if gas == "CH2O" else GAS[gas][0]           # formaldehyde: refs/wikipediaformaldehyde2026.yaml
    return own - GAS["CO2"][0] - h / 2 * GAS["H2O"][0]


def above(m, a):
    """The share of the mass in chains with more than m carbon atoms, for the chance a to grow."""
    return (1 + m * (1 - a)) * a ** m


def share(n, a):
    return n * (1 - a) ** 2 * a ** (n - 1)


def group(low, high, a):
    return above(low - 1, a) - (above(high, a) if high else 0.0)


def both(celsius, bar, co, co2, h2):
    """Methanol, water and carbon monoxide at equilibrium with both reactions, in moles for the moles that go in."""
    k1, k2 = constant("methanol", celsius), 1 / constant("shift", celsius)

    def water(x):
        """The water y for a given methanol x, from the shift: K2 = (CO)(H2O) / ((CO2)(H2))."""
        return root(lambda y: (co - x + y) * y - k2 * (co2 - y) * (h2 - 2 * x - y), max(0.0, x - co) + 1e-12, co2 - 1e-12) if co2 > 0 else 0.0

    def gap(x):
        y = water(x)
        n = co + co2 + h2 - 2 * x
        return x * n * n - k1 * bar ** 2 * (co - x + y) * (h2 - 2 * x - y) ** 2

    x = root(gap, 1e-9, min(co + co2, h2 / 2) * 0.98)
    y = water(x)
    return x, y, co - x + y


HYDROGEN = 50.0                                                 # MWh for one tonne of hydrogen from water (schueth2026)
TONNE = {"co2": molar("CO2") / METHANOL, "h2": 3 * molar("H2") / METHANOL, "water": molar("H2O") / METHANOL, "methane": molar("CH4") / METHANOL}
LITRE = 0.791                                                   # kg
assert (round(TONNE["co2"], 2), round(TONNE["h2"], 3), round(TONNE["water"], 2), round(TONNE["methane"], 2)) == (1.37, 0.189, 0.56, 0.50)
assert [round(burn(g)) for g in ("CH4", "CH3OH", "CH2O", "CO", "CO2")] == [802, 676, 527, 283, 0]
assert [round(100 * group(lo, hi, 0.76)) for _, lo, hi, _ in GROUPS] == [6, 29, 48, 15, 2]
assert [round(100 * methanol(t, p)) for p in (50, 100) for t in (200, 250, 300)] == [80, 52, 19, 88, 71, 41]


# ------------------------------------------------------------------------------------------ molecules
def _shapes():
    """The balls of the molecules as (symbol, x, y), a heavy atom with radius 1."""
    co, ch, oh = 1.6, 1.35, 1.3

    def off(p, d, a):
        return p[0] + d * math.cos(math.radians(a)), p[1] + d * math.sin(math.radians(a))

    def methyl(p, side):
        return [("H", *off(p, ch, side + a)) for a in (-70, 0, 70)]

    o, z = (0.0, 0.0), (co, 0.0)
    acid = [off(z, co, 55), off(z, co, -55)]
    return {
        "H2": [("H", -0.55, 0), ("H", 0.55, 0)],
        "H2O": [("O", 0, 0), ("H", *off(o, oh, -38)), ("H", *off(o, oh, 218))],
        "O2": [("O", -0.75, 0), ("O", 0.75, 0)],
        "CO": [("C", -0.75, 0), ("O", 0.75, 0)],
        "CO2": [("C", 0, 0), ("O", -1.5, 0), ("O", 1.5, 0)],
        "CH4": [("C", 0, 0)] + [("H", *off(o, ch, a)) for a in (45, 135, 225, 315)],
        "CH3OH": [("C", 0, 0), ("O", *z), ("H", *off(z, oh, 60))] + methyl(o, 180),
        "CH2O": [("C", 0, 0), ("O", 1.5, 0), ("H", *off(o, ch, 122)), ("H", *off(o, ch, 238))],
        "HCOOH": [("C", 0, 0), ("O", *off(o, 1.5, 60)), ("O", *off(o, co, -60)), ("H", *off(off(o, co, -60), oh, 0)), ("H", *off(o, ch, 180))],
        "C2H4": [("C", -0.75, 0), ("C", 0.75, 0)] + [("H", *off((s * 0.75, 0), ch, a)) for s, a in ((-1, 120), (-1, 240), (1, 60), (1, -60))],
        "CH3": [("C", 0, 0)] + methyl(o, 180),
        "CH3I": [("C", 0, 0), ("I", 1.9, 0)] + methyl(o, 180),
        "CH3COOH": [("C", 0, 0), ("C", *z), ("O", *acid[0]), ("O", *acid[1]), ("H", *off(acid[1], oh, 10))] + methyl(o, 180),
    }


SHAPES = _shapes()
SIZE = {"H": 0.62, "I": 1.3, "Rh": 1.7}


def mol(c, x, y, name, r=0.24, turn=0.0, show="mark"):
    """One molecule with the middle of its heavy atoms at (x, y). r is the radius of a carbon atom in centimetres."""
    balls = SHAPES[name]
    heavy = [b for b in balls if b[0] != "H"] or balls
    mx, my = (sum(b[k] for b in heavy) / len(heavy) for k in (1, 2))
    a = math.radians(turn)
    for s, u, v in sorted(balls, key=lambda b: SIZE.get(b[0], 1)):
        u, v = u - mx, v - my
        elements.atom(c, (x + r * (u * math.cos(a) - v * math.sin(a)), y + r * (u * math.sin(a) + v * math.cos(a))), s, r=r * SIZE.get(s, 1), show=show)


# ------------------------------------------------------------------------------------------ the ladder
RUNGS = (("CH4", "methane", "$-4$"), ("CH3OH", "methanol", "$-2$"), ("CH2O", "formaldehyde", "$0$"), ("CO", "carbon monoxide", "$+2$"), ("CO2", "carbon dioxide", "$+4$"))


def ladder(c, x0, x1, y0, step, r=0.22, names=True):
    """The ladder with methane on the lowest rung. Gives the heights of the rungs."""
    ys = [y0 + step * k for k in range(5)]
    for x in (x0, x1):
        c.segment((x, y0 - 0.45), (x, ys[-1] + 0.75), color=GREY, width=2.4)
    for (gas, name, number), y in zip(RUNGS, ys):
        c.segment((x0, y - 0.38), (x1, y - 0.38), color=GREY, width=2.0)
        mol(c, x0 + 0.85, y + 0.12, gas, r)
        if names:
            words(c, x0 + 1.65, y + 0.1, name, pos="right")
        words(c, x0 - 0.2, y + 0.1, number, pos="left", colour=ENERGY)
    return ys


__all__ = [n for n in dir() if not n.startswith("__")]
