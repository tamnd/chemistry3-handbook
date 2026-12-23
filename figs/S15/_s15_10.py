"""Shared by the figures of S15, Chapter 10: the volume of one mole in four states, the molar masses, a cube, a room, a litre box, a map with
the road for gases, and a small person.

VM is the volume of one mole of a perfect gas in L, from the gas constant. The two at 0 degrees are the numbers of the CODATA list (codata2022).
"""

import math

from _s15 import GREY, MARK, STRUT

from chb.figlib import FILL, tint
from chb.figlib import chem as ch

R_GAS = 8.31446261815324                            # J/(mol K)
MASS = {"H2": 2.016, "He": 4.003, "CH4": 16.04, "NH3": 17.03, "Ne": 20.18, "N2": 28.02, "CO": 28.01, "O2": 32.00, "Ar": 39.95, "CO2": 44.01, "SO2": 64.06,
        "Kr": 83.80}                                # g/mol
AIR = 28.97


def vm(celsius, bar):
    """The volume of one mole of a perfect gas in L."""
    return R_GAS * (celsius + 273.15) / (bar * 1e5) * 1000


VM = vm(25, 1)
assert [round(v, 2) for v in (VM, vm(0, 1), vm(0, 1.01325), vm(20, 1.01325), vm(37, 1))] == [24.79, 22.71, 22.41, 24.06, 25.79]
assert round((VM * 1000) ** (1 / 3), 1) == 29.2    # the edge of the cube in cm

F = {"H2": r"$\mathrm{H_2}$", "He": "He", "CH4": r"$\mathrm{CH_4}$", "NH3": r"$\mathrm{NH_3}$", "Ne": "Ne", "N2": r"$\mathrm{N_2}$", "CO": "CO",
     "O2": r"$\mathrm{O_2}$", "Ar": "Ar", "CO2": r"$\mathrm{CO_2}$", "SO2": r"$\mathrm{SO_2}$", "Kr": "Kr", "H2O": r"$\mathrm{H_2O}$"}
LIGHT, HEAVY, PLAIN = "#1D4ED8", "#B45309", "#6B7280"            # the tint of a cloud that rises, sinks, or stays; the words say it too
WOOD = "#92400E"


def words(c, x, y, lines, step=0.42, **kw):
    """Lines of words under each other, the first with its middle at the height y."""
    for k, t in enumerate([lines] if isinstance(lines, str) else lines):
        c.text((x, y - step * k), STRUT + t, **kw)


def cube(c, x, y, a, colour=MARK, k=0.3, open_=False):
    """A cube with the lower left corner of its front at (x, y) and the edge a. Gives the width of the whole picture."""
    d = k * a
    how = {"width": 0.9, "color": colour, "dash": "dashed" if open_ else "solid"}
    c.path([(x, y + a), (x + a, y + a), (x + a + d, y + a + d), (x + d, y + a + d)], closed=True, fill=tint(colour, 0.93), **how)
    c.path([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, fill=tint(colour, 0.84), **how)
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, fill=tint(colour, 0.9), **how)
    return a + d


def gas_cube(c, x, y, a, contents, seed=1, r=0.2, colour=GREY, gap=0.25):
    """A cube with some molecules in its front."""
    from chb.figlib.particles import Vessel
    wide = cube(c, x, y, a, colour, k=0.2)
    ch.fill(c, Vessel((x + 0.04, y + 0.04, x + a - 0.04, y + a - 0.04)), contents, r=r, seed=seed, gap=gap)
    return wide


def litre(c, x, y, w, contents, seed=1, r=0.2, name="", open_=False, gap=None):
    """A closed box, one litre, with its lower left corner at (x, y), and molecules in it. open_ is an empty box to fill."""
    if open_:
        c.rounded_rect(x, y, x + w, y + w, 0.04, color="muted", width=0.9, dash="dashed", fill="white")
        c.text((x + w / 2, y + w / 2), "?", size="large")
    else:
        v = ch.box(c, x, y, x + w, y + w)
        if contents:
            ch.fill(c, v, contents, r=r, seed=seed, gap=gap)
    if name:
        c.text((x + w / 2, y - 0.32), STRUT + name)


def dimension(c, p, q, t, side=1):
    """A line with two arrow heads from p to q and its length t beside it."""
    c.path([p, q], width=0.8, color=MARK, arrow="<->")
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    d = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) + 90 * side
    c.text(m, STRUT + t, pos=d, color=MARK, gap=3)


def room(c, x, y, w, h):
    """A room from the side: floor, ceiling and two walls, with the lower left corner at (x, y)."""
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=None, fill=tint(GREY, 0.96), layer=FILL)
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, width=1.2)


def cloud(c, x, y, w, h, colour):
    """A cloud with no sharp edge: ellipses in each other, the inner ones darker."""
    for k, t in ((1.0, 0.86), (0.78, 0.74), (0.5, 0.6)):
        pts = [(x + k * w / 2 * math.cos(a) * (1 + 0.07 * math.cos(5 * a)), y + k * h / 2 * math.sin(a) * (1 + 0.07 * math.sin(4 * a)))
               for a in (math.radians(6 * i) for i in range(60))]
        c.path(pts, closed=True, color=None, fill=tint(colour, t))


def person(c, x, y, h=1.7, phone=False, colour="ink"):
    """A small person who stands with the feet at (x, y)."""
    c.circle((x, y + 0.88 * h), 0.1 * h, width=0.9, fill="white")
    c.segment((x, y + 0.78 * h), (x, y + 0.4 * h), width=1.4, color=colour)
    for s in (-1, 1):
        c.segment((x, y + 0.4 * h), (x + s * 0.12 * h, y), width=1.4, color=colour)
    c.segment((x, y + 0.7 * h), (x - 0.17 * h, y + 0.46 * h), width=1.4, color=colour)
    if phone:
        c.path([(x, y + 0.7 * h), (x + 0.2 * h, y + 0.66 * h), (x + 0.13 * h, y + 0.86 * h)], width=1.4, color=colour)
        c.rounded_rect(x + 0.1 * h, y + 0.8 * h, x + 0.16 * h, y + 0.95 * h, 0.01, width=0.5, fill="ink")
    else:
        c.segment((x, y + 0.7 * h), (x + 0.17 * h, y + 0.46 * h), width=1.4, color=colour)


# ----------------------------------------------------------------------------------------------------------------- the map
def place(c, x, y, lines, strong=False, new=False, w=2.7, h=1.35):
    """A place of the map with its middle at (x, y)."""
    colour = MARK if strong or new else GREY
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.16, color=colour, width=1.7 if strong else 1.2 if new else 0.9, fill=tint(colour, 0.82 if strong else 0.93))
    words(c, x, y + 0.21 * (len(lines) - 1), lines)
    return x, y, w, h


def road(c, a, b, there, back):
    """Two arrows between the place a (the moles) and the place b. there stands beside the arrow away from the moles, back beside the other."""
    (x, y, w, h), (u, v, p, q) = a, b
    if abs(v - y) < 0.01:                          # side by side
        s = 1 if u > x else -1
        x0, x1 = x + s * (w / 2 + 0.12), u - s * (p / 2 + 0.12)
        c.arrow((x0, y + 0.2), (x1, y + 0.2), color=MARK, width=1.1)
        c.arrow((x1, y - 0.2), (x0, y - 0.2), color=MARK, width=1.1)
        c.label(((x0 + x1) / 2, y + 0.24), there, pos="above", gap=2, color=MARK)
        c.label(((x0 + x1) / 2, y - 0.24), back, pos="below", gap=2, color=MARK)
        return
    s = 1 if v > y else -1
    y0, y1 = y + s * (h / 2 + 0.1), v - s * (q / 2 + 0.1)
    c.arrow((x - 0.22, y0), (x - 0.22, y1), color=MARK, width=1.1)
    c.arrow((x + 0.22, y1), (x + 0.22, y0), color=MARK, width=1.1)
    c.label((x - 0.28, (y0 + y1) / 2), there, pos="left", gap=2, color=MARK)
    c.label((x + 0.28, (y0 + y1) / 2), back, pos="right", gap=2, color=MARK)
