"""Shared by the figures of P2, Chapter 2: the colours of the chapter, its glasses and particles, and the numbers of the
text. The same substance has the same colour in each figure. A number that the text gives is checked here with `assert`.
"""

import math
import random

from chb.figlib import BACK, tint
from chb.figlib import chem as ch
from chb.figlib import elements as el

DYE = "#1557B0"          # the blue food colour
SUGAR = "#C9862B"        # a sugar molecule
ACID = "#8A5A00"         # an acid molecule, ethanoic or citric
BASE = "#6A3FA0"         # hydroxide
SOLID = "#5A6470"        # a white solid, as a grey that shows on paper
MARK = "#0F6868"         # a line or an area that is not a substance: a reading, a fit, a limit

NA = 6.02214076e23       # 1/mol
M_DYE = 37 * 12.011 + 34 * 1.008 + 2 * 14.007 + 2 * 22.990 + 9 * 15.999 + 3 * 32.06     # C37H34N2Na2O9S3, g/mol
M_NACL = 22.990 + 35.45
M_WATER = 2 * 1.008 + 15.999
assert round(M_DYE, 1) == 792.8 and round(M_NACL, 2) == 58.44

# The eight glasses of the opening: 1 mg of dye in 200 mL, then one tenth into the next.
N_DROP = 1e-3 / M_DYE * NA
assert round(N_DROP / 1e17, 1) == 7.6
GLASSES = [N_DROP / 10 ** k for k in range(8)]
assert 7.5e10 < GLASSES[7] < 7.7e10


def dye_colour(share, depth=6.0):
    """The colour of the glass that holds this share of the first one. The red light goes by the law of Beer and
    Lambert with 1.30e5 L/(mol cm); green and blue lose one tenth and three hundredths as many powers of ten."""
    a = 1.30e5 * (1e-3 / M_DYE / 0.200) * share * depth
    return "#" + "".join(f"{round(255 * 10 ** (-a * k)):02X}" for k in (1.0, 0.10, 0.03))


def glass(c, x, y, w, h, full, fill=None, width=1.0):
    """A plain glass with its lower left corner at (x, y), filled to the part `full` of its height."""
    level = y + full * h
    if fill:
        c.path([(x, y), (x + w, y), (x + w, level), (x, level)], color=None, closed=True, layer=BACK, fill=fill)
        c.segment((x, level), (x + w, level), color="muted", width=0.6)
    lip = 0.035 * w
    c.path([(x - lip, y + h + lip), (x, y + h - lip), (x, y), (x + w, y), (x + w, y + h - lip),
            (x + w + lip, y + h + lip)], width=width)
    return level


CLEAR = tint("#5B8DB8", 0.84)      # water with no colour of its own


def sign(c, p, text, r):
    """A plus or a minus on an ion, drawn as lines so that it reads at each size."""
    c.segment((p[0] - r, p[1]), (p[0] + r, p[1]), width=0.9)
    if text == "+":
        c.segment((p[0], p[1] - r), (p[0], p[1] + r), width=0.9)


def cation(c, p, r=0.34, colour=None):
    c.circle(p, r, color="ink", width=0.5, fill=colour or el.colour("Na"))
    sign(c, p, "+", 0.5 * r)


def anion(c, p, r=0.5, colour=None):
    c.circle(p, r, color="ink", width=0.5, fill=colour or el.colour("Cl"))
    sign(c, p, "-", 0.42 * r)


def sugar(c, p, r=0.72, turn=0.0):
    """One sucrose molecule as a sign: two rings that hang together, and not its real shape."""
    a = math.radians(turn)
    for d in (-1, 1):
        q = (p[0] + d * 0.58 * r * math.cos(a), p[1] + d * 0.58 * r * math.sin(a))
        n = 6 if d < 0 else 5
        pts = [(q[0] + 0.6 * r * math.cos(a + 2 * math.pi * k / n), q[1] + 0.6 * r * math.sin(a + 2 * math.pi * k / n))
               for k in range(n)]
        c.path(pts, closed=True, color="ink", width=0.5, fill=SUGAR)


def water(c, p, r=0.22, turn=0.0):
    """One water molecule in the pale colour of a background."""
    a = math.radians(turn)
    for d in (-52, 52):
        q = (p[0] + 1.0 * r * math.cos(a + math.radians(d)), p[1] + 1.0 * r * math.sin(a + math.radians(d)))
        c.circle(q, 0.55 * r, color="muted", width=0.35, fill="white")
    c.circle(p, r, color="muted", width=0.35, fill=tint(el.colour("O"), 0.72))


def places(x0, y0, x1, y1, radii, seed=1, gap=0.12, tries=400):
    """Places at random for discs with these radii, none nearer to another than gap. The order is that of radii. A box
    that fills up before the last disc starts again."""
    rnd = random.Random(seed)
    for _ in range(300):
        out = []
        for r in radii:
            for _ in range(tries):
                p = (rnd.uniform(x0 + r + gap, x1 - r - gap), rnd.uniform(y0 + r + gap, y1 - r - gap))
                if all(math.dist(p, q) >= r + s + gap for q, s in out):
                    out.append((p, r))
                    break
            else:
                break
        if len(out) == len(radii):
            return [p for p, _ in out]
    raise ValueError("the box is too small for the particles")


def view_box(c, x0, y0, x1, y1):
    c.rounded_rect(x0, y0, x1, y1, 0.3, color="muted", width=0.6)


# The ions of the section on precipitates: radius in the drawing, colour, charge.
IONS = {"Mg^2+": (0.42, el.colour("Mg"), 2), "SO4^2-": (0.62, el.colour("S"), -2), "Na+": (0.42, el.colour("Na"), 1),
        "CO3^2-": (0.56, "#9AA3AE", -2)}


def ion(c, p, name, pale=False):
    """An ion as a disc with one sign for each unit of charge. A pale one is a spectator."""
    r, colour, charge = IONS[name]
    c.circle(p, r, color="muted" if pale else "ink", width=0.35 if pale else 0.5, fill=tint(colour, 0.8) if pale else colour)
    if not pale:
        n, s = abs(charge), 0.4 * r if abs(charge) == 1 else 0.26 * r
        for k in range(n):
            sign(c, (p[0] + (k - (n - 1) / 2) * 0.8 * r, p[1]), "+" if charge > 0 else "-", s)


# The two liquids of the section on precipitates, before and after: four units of each salt.
MIXED = {"Mg^2+": 4, "SO4^2-": 4, "Na+": 8, "CO3^2-": 4}
assert ch.conserved({"Mg^2+": 1, "CO3^2-": 1}, {"MgCO3": 1})
assert ch.conserved({"NaCl": 1}, {"Na+": 1, "Cl-": 1})
