"""Shared by the titration figures of P2, Chapter 2: the acid molecule, the hydroxide ion, the pink of the indicator and the
numbers of ex:sol-vinegar."""

import math

from _p2_02 import ACID, BASE, anion, tint

from chb.figlib import chem as ch
from chb.figlib import elements as el

PINK = "#D6337C"
C_BASE, V_ACID, TITRE = 0.100, 5.00, 41.6          # mol/L, mL, mL
C_ACID = C_BASE * TITRE / V_ACID
assert round(C_ACID, 3) == 0.832 and round(C_ACID * 60.052 / 10, 1) == 5.0             # mol/L; g in 100 mL
assert ch.conserved({"CH3COOH": 1, "OH^-": 1}, {"CH3COO^-": 1, "H2O": 1})

KA, KW = 10 ** -4.756, 1.0e-14                      # PubChem, 25 degrees; the ion product of water


def hydroxide_free(v, flask=50.0):
    """mol/L of free hydroxide after v mL of base, for V_ACID made up with water to `flask` mL. Charge balance."""
    volume = flask + v
    na, ca = C_BASE * v / volume, C_ACID * V_ACID / volume
    lo, hi = -14.0, 0.0
    for _ in range(80):
        h = 10 ** ((lo + hi) / 2)
        if na + h - KW / h - ca * KA / (KA + h) > 0:
            hi = (lo + hi) / 2
        else:
            lo = (lo + hi) / 2
    return KW / 10 ** lo


def acid(c, p, turn=0.0, r=0.42):
    """An ethanoic acid molecule as a sign: the part that stays, and the hydrogen atom that it can give."""
    t = math.radians(turn)
    q = (p[0] + r * math.cos(t), p[1] + r * math.sin(t))
    c.circle(q, 0.48 * r, width=0.5, fill="white")
    c.circle((p[0] - 0.19 * r * math.cos(t), p[1] - 0.19 * r * math.sin(t)), r, width=0.5, fill=tint(ACID, 0.35))


def ethanoate(c, p, r=0.42):
    anion(c, p, r, colour=tint(ACID, 0.35))


def hydroxide(c, p, turn=0.0, r=0.4):
    t = math.radians(turn)
    c.circle((p[0] + r * math.cos(t), p[1] + r * math.sin(t)), 0.48 * r, width=0.5, fill="white")
    anion(c, p, r, colour=tint(BASE, 0.45))


NA_COLOUR = el.colour("Na")
