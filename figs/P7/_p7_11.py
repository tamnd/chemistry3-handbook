"""Shared by the figures of P7, Chapter 11: the impedance of a model electrode, the two measured spectra of the chapter, and a graph with the
same scale on both axes. For one square centimetre the numbers are in ohm cm^2, for a whole cell in thousandths of an ohm. The imaginary part
is plotted with its sign turned round, as in the text."""

import cmath
import math

from _p7 import GREY, METAL, STRUT, WATER, tint
from _p7_01 import names, rows
from _p7_05 import say
from _p7_numbers import F, R, T

from chb.figlib import MARK
from chb.figlib import physics as ph

LIQUID, STEP, LAYER = 5.0, 25.7, 20e-6                 # ohm cm^2, ohm cm^2, F/cm^2: the electrode of the chapter, 1.0 mA/cm^2
D = 7e-10                                              # m^2/s
WALK = 1e4 * R * T / (F * F * math.sqrt(2)) * 2 / math.sqrt(D)      # ohm cm^2 s^(-1/2), both partners at 1.0 mol/m^3
VOLTAGE, CURRENT = "accent", "ink"                     # the voltage is a solid line, and the current a broken one


def impedance(nu, liquid=LIQUID, step=STEP, layer=LAYER, walk=0.0):
    """The liquid in a row with the layer, and beside the layer the step with the walk behind it."""
    w = 2 * math.pi * nu
    return liquid + 1 / (1j * w * layer + 1 / (step + walk * (1 - 1j) / math.sqrt(w)))


def top(step=STEP, layer=LAYER):
    """The frequency at the top of the half circle, in Hz."""
    return 1 / (2 * math.pi * step * layer)


def sweep(fast, slow, n=240):
    """Frequencies from fast to slow in equal steps of their logarithm."""
    return [fast * (slow / fast) ** (k / n) for k in range(n + 1)]


POINT = impedance(310)
assert round(top(), 1) == 309.6 and round(WALK, 1) == 142.3
assert round(abs(POINT), 1) == 22.0 and round(-math.degrees(cmath.phase(POINT))) == 36


def _read(folder, table):
    return [(float(r["frequency_Hz"]), 1000 * float(r["z_real_ohm"]), -1000 * float(r["z_imag_ohm"])) for r in rows(folder, table)]


CELL, CAPACITOR = _read("cell-spectrum", "first-cell"), _read("capacitor-spectrum", "capacitor")      # (Hz, Z', -Z'') in mohm
assert len(CELL) == 44 and len(CAPACITOR) == 29 and max(CELL[8:35], key=lambda p: p[2])[2] == CELL[14][2]


# ------------------------------------------------------------------------------------------ our fits to the first cell
SPREAD = [k / 20 for k in range(-80, 81)]
BELL = [math.exp(-x * x / 2) for x in SPREAD]


def fitted(nu, foils, coil, walk, arcs, width=0.0):
    """The wires, the foils, a walk and some half circles, in mohm. arcs has pairs (mohm, ln of the time in s); with a width each time is a crowd."""
    w = 2 * math.pi * nu
    z = foils + 1j * w * coil * 1e-6 + walk * (1 - 1j) / math.sqrt(w)
    for r, t in arcs:
        if width:
            z += sum(r * g / sum(BELL) / (1 + 1j * w * math.exp(t + width * x)) for x, g in zip(SPREAD, BELL, strict=True))
        else:
            z += r / (1 + 1j * w * math.exp(t))
    return z


FITS = {                                               # least squares over the 37 points below 2200 Hz; coils in nH
    "one": (14.194, 55.6, 1.132, ((3.585, -7.166),)),
    "three": (13.588, 95.7, 1.076, ((0.803, -5.715), (1.888, -7.104), (1.607, -8.505))),
    "crowd": (13.393, 101.3, 1.071, ((4.503, -7.484),), 1.188),
}


def miss(name):
    """The root of the mean square of the distance between the points below 2200 Hz and a fit, in mohm."""
    d = [abs(fitted(f, *FITS[name]) - (a - 1j * b)) for f, a, b in CELL if f < 2200]
    return math.sqrt(sum(x * x for x in d) / len(d))


assert [round(miss(n), 2) for n in FITS] == [0.21, 0.03, 0.03]


# ------------------------------------------------------------------------------------------ drawing
def plane(c, x0, y0, unit, xr, yr, xt, yt, of="ohm cm²", xl=None, yl=None, grid=True, words=True, down=0.78, cross=False):
    """The graph of a spectrum: unit is the length of one ohm in centimetres on both axes. cross puts the level axis at the height 0."""
    f = ph.Frame(c, xr, yr, box=(x0, y0, x0 + unit * (xr[1] - xr[0]), y0 + unit * (yr[1] - yr[0])))
    f.axes("", "", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl, over=0.15, grid=grid, xat=0 if cross else None)
    if words:
        names(c, f, f"$Z'$, {of}", f"$-Z''$, {of}", down=down, up=0.26)
    assert abs(f.kx - f.ky) < 1e-9
    return f


def trace(c, f, zs, **kw):
    """A curve through impedances."""
    c.curve([f(z.real, -z.imag) for z in zs], **kw)


def dots(c, f, points, r=0.06, color="ink"):
    """Measured points (Hz, Z', -Z'') as filled dots."""
    for _, a, b in points:
        c.circle(f(a, b), r, color=color, width=0.4, fill=color, layer=MARK)


def computed(c, f, z, r=0.07, color="accent"):
    """A computed point on a computed curve."""
    c.circle(f(z.real, -z.imag), r, color=color, width=0.9, fill="white", layer=MARK)


def swing(c, x0, x1, y, height, ahead=0.0, turns=1.5, start=0.0, **kw):
    """A wave with its top at the left edge when nothing is ahead; ahead and start are in parts of a swing."""
    n = 160
    pts = [(x0 + (x1 - x0) * k / n, y + height * math.cos(2 * math.pi * (start + turns * k / n + ahead))) for k in range(n + 1)]
    c.curve(pts, **kw)


def resistor(c, x, y, length=0.8, height=0.3, color="ink", fill="white"):
    """A resistor in a level wire, with its middle at (x, y)."""
    a, b = length / 2, height / 2
    c.path([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)], closed=True, color=color, width=1.1, fill=fill, layer=MARK)


def capacitor(c, x, y, height=0.5, gap=0.16, color="ink"):
    """Two plates in a level wire, with their middle at (x, y). The wire has to leave the gap free."""
    for s in (-1, 1):
        c.segment((x + s * gap / 2, y - height / 2), (x + s * gap / 2, y + height / 2), color=color, width=1.8, layer=MARK)


def walker(c, x, y, height=0.34, color="ink"):
    """The slow walk in a level wire: a box that is open on the side of the liquid, after the usual sign W."""
    b = height / 2
    c.path([(x - 0.4, y - b), (x + 0.4, y - b), (x + 0.4, y + b), (x - 0.4, y + b)], closed=True, color="white", width=0.2, fill="white", layer=MARK)
    c.path([(x - 0.4, y + b), (x - 0.2, y - b), (x, y + b), (x + 0.2, y - b), (x + 0.4, y + b)], color=color, width=1.2, layer=MARK)


def circuit(c, x0, x1, y, rise=0.75, walk=False, inks=("ink", "ink", "ink"), size=0.8):
    """The liquid in a row with the layer (upper way) and the step (lower way). Gives the middles of liquid, layer and step."""
    xl, xa, xb = x0 + 0.17 * (x1 - x0), x0 + 0.37 * (x1 - x0), x1 - 0.1 * (x1 - x0)
    m = (xa + xb) / 2
    c.segment((x0, y), (xa, y), width=1.0)
    c.segment((xb, y), (x1, y), width=1.0)
    c.path([(m - 0.08, y + rise), (xa, y + rise), (xa, y - rise), (xb, y - rise), (xb, y + rise), (m + 0.08, y + rise)], width=1.0)
    for p in ((x0, y), (x1, y)):
        c.circle(p, 0.06, width=0.9, fill="white", layer=MARK)
    resistor(c, xl, y, length=size, color=inks[0])
    capacitor(c, m, y + rise, color=inks[1])
    s = m - 0.55 if walk else m
    resistor(c, s, y - rise, length=size, color=inks[2])
    if walk:
        walker(c, m + 0.55, y - rise)
    return (xl, y), (m, y + rise), (s, y - rise)


__all__ = ["BELL", "CAPACITOR", "CELL", "CURRENT", "D", "FITS", "GREY", "LAYER", "LIQUID", "MARK", "METAL", "POINT", "SPREAD", "STEP", "STRUT", "VOLTAGE", "WALK",
           "WATER", "capacitor", "circuit", "resistor", "walker", "F", "R", "T", "computed", "dots", "fitted", "impedance", "miss", "names", "plane", "say", "sweep", "swing", "tint", "top", "trace"]
