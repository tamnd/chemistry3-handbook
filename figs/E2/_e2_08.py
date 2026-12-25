"""Shared by the figures of E2, Chapter 8: the oxygen sag, the numbers of the chapter from its data sets, and small drawings.

The curves below a pipe come from `lack` and `left`, the formulas law:bod-sag and eq:bod-demand-left of the text. The substance
that the figures follow is the oxygen, in red.
"""

from _e2_02 import (
    AIR,
    BACK,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SKY,
    SOIL,
    STUFF,
    WATER,
    WET,
    Plot,
    bottle,
    card,
    clock,
    cloud,
    dots,
    drop,
    figure,
    flow,
    ground,
    house,
    lines,
    math,
    np,
    page,
    person,
    room,
    rows,
    spread,
    sun,
    tint,
    words,
)
from chb.figlib import chem as ch

FULL_AT = {int(r["temperature_C"]): float(r["oxygen_mg_per_L_at_760_mmHg"]) for r in rows("A1/oxygen-in-water/extract/oxygen.csv") if float(r["temperature_C"]).is_integer()}
S20 = FULL_AT[20]                         # mg/L, the saturation at 20 degrees C and 1013 hPa
KD, KR = 0.3, 0.6                         # per day, the river of the text
WASTE = SOIL                              # the demand that is left
GREEN = "#65A30D"                         # algae
NITROGEN, PHOSPHORUS, CARBON = "#2563EB", "#C2410C", "#374151"


def left(t, l0=20.0, kd=KD):
    """The oxygen demand that is left after t days, in mg/L."""
    return l0 * np.exp(-kd * np.asarray(t, float))


def lack(t, l0=20.0, d0=1.0, kd=KD, kr=KR):
    """The deficit after t days, in mg/L: the formula of Streeter and Phelps."""
    t = np.asarray(t, float)
    return kd * l0 / (kr - kd) * (np.exp(-kd * t) - np.exp(-kr * t)) + d0 * np.exp(-kr * t)


def lowest(l0=20.0, d0=1.0, kd=KD, kr=KR):
    """The day of the largest deficit, and this deficit in mg/L."""
    t = math.log(kr / kd * (1 - d0 * (kr - kd) / (kd * l0))) / (kr - kd)
    return t, float(lack(t, l0, d0, kd, kr))


def walk(step=0.5, until=5.0, l0=20.0, d0=1.0):
    """The walk of the text in steps: days and oxygen in mg/L."""
    t, demand, d, out = 0.0, l0, d0, [(0.0, S20 - d0)]
    while t < until - 1e-9:
        demand, d = demand - step * KD * demand, d + step * (KD * demand - KR * d)
        t += step
        out.append((t, S20 - d))
    return out


assert abs(lowest()[0] - 2.14) < 0.005 and abs(lowest()[1] - 5.26) < 0.005


# ------------------------------------------------------------------------------------------------ small drawings
def swimmer(c, x, y, s=0.4, turn=0.0, color="#64748B", dead=False, right=False):
    """A fish with its middle at (x, y). It looks to the left, or to the right, and is then turned by turn degrees. A dead one
    lies on its back and has a cross for its eye."""
    a = math.radians(turn)
    f, g = (-1 if right else 1), (-1 if dead else 1)
    at = lambda u, v: (x + s * (f * u * math.cos(a) - g * v * math.sin(a)), y + s * (f * u * math.sin(a) + g * v * math.cos(a)))
    t = np.linspace(0, 1, 30)
    back = [(2 * v - 1, 0.46 * math.sin(math.pi * v) ** 0.8) for v in t]
    c.polygon([at(*p) for p in ((0.85, 0), (1.5, 0.45), (1.32, 0), (1.5, -0.45))], fill=tint(color, 0.35), color=color, width=0.8)
    c.polygon([at(u, v) for u, v in back] + [at(u, -v) for u, v in back[::-1]], fill=tint(color, 0.7 if dead else 0.5), color=color, width=1.0)
    c.path([at(-0.25, 0.28), at(-0.15, 0), at(-0.25, -0.28)], color=color, width=0.7)
    e = (-0.6, 0.12)
    if dead:
        for k in (-1, 1):
            c.segment(at(e[0] - 0.09, e[1] - 0.09 * k), at(e[0] + 0.09, e[1] + 0.09 * k), color=INK, width=0.7)
    else:
        c.point(at(*e), color=INK, r=0.9)


def waves(c, x0, x1, y, color=WATER, high=0.05, long=0.9, width=1.1):
    n = int((x1 - x0) / 0.08)
    c.path([(x0 + (x1 - x0) * k / n, y + high * math.sin(2 * math.pi * (x1 - x0) * k / n / long)) for k in range(n + 1)], color=color, width=width)


def reed(c, x, y, h=1.4, lean=0.12):
    """A reed with a brown head, that stands on (x, y)."""
    c.path([(x, y), (x + 0.4 * lean * h, y + 0.5 * h), (x + lean * h, y + h)], color=LIFE, width=1.2)
    c.segment((x + 0.8 * lean * h, y + 0.8 * h), (x + 0.98 * lean * h, y + 0.98 * h), color=SOIL, width=3.4)
    c.path([(x, y), (x - 0.12 * h, y + 0.4 * h), (x - 0.3 * h, y + 0.6 * h)], color=LIFE, width=1.0)


def microbe(c, x, y, s=0.16, turn=0.0, color="#7E22CE", dead=False):
    """A microbe, many thousand times too large: a rod with a tail. A dead one is grey with a cross."""
    a = math.radians(turn)
    at = lambda u, v: (x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a)))
    ink = GREY if dead else color
    cap = [(1 + 0.5 * math.cos(b), 0.5 * math.sin(b)) for b in np.linspace(-math.pi / 2, math.pi / 2, 10)]
    c.polygon([at(*p) for p in cap] + [at(-u, -v) for u, v in cap], color=ink, fill=tint(ink, 0.6), width=0.9)
    c.path([at(1.5 + 0.12 * k, 0.22 * math.sin(1.3 * k)) for k in range(9)], color=ink, width=0.7)
    if dead:
        c.segment(at(-0.8, -0.8), at(0.8, 0.8), color=STUFF, width=1.0)
        c.segment(at(-0.8, 0.8), at(0.8, -0.8), color=STUFF, width=1.0)


def cross(c, x, y, r=0.3, color="#B91C1C", width=2.2):
    for s in (-1, 1):
        c.segment((x - r, y - r * s), (x + r, y + r * s), color=color, width=width)


def pipe(c, x, y, long=0.8):
    """The mouth of a pipe that looks down at (x, y), and waste water that falls out of it."""
    c.polygon([(x - 0.16, y), (x + 0.16, y), (x + 0.16, y + long), (x - 0.16, y + long)], fill="#9CA3AF", color=INK, width=0.9)
    c.polygon([(x - 0.22, y), (x + 0.22, y), (x + 0.22, y + 0.12), (x - 0.22, y + 0.12)], fill="#6B7280", color=INK, width=0.8)


def dotted(p, y, words_, x, color=GREY, pos="right", **kw):
    """The broken line of a border in a plot, with its name."""
    p.level(y, color=color, width=1.0)
    p.text(x, y, words_, color, pos=pos, size=FINE, halo=True, **kw)


__all__ = ["AIR", "BACK", "BLUE", "CARBON", "COMPUTED", "FILL", "FINE", "FULL", "FULL_AT", "GREEN", "GREY", "INK", "KD", "KR", "LIFE", "NITROGEN",
           "PHOSPHORUS", "S20", "SKY", "SOIL", "STUFF", "WASTE", "WATER", "WET", "Plot", "bottle", "card", "ch", "clock", "cloud", "cross", "dots",
           "dotted", "drop", "figure", "flow", "ground", "house", "lack", "left", "lines", "lowest", "math", "microbe", "np", "page", "person",
           "pipe", "reed", "room", "rows", "spread", "sun", "swimmer", "tint", "walk", "waves", "words"]
