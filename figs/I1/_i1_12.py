"""Shared by the figures of I1, Chapter 12: the prices of the first electron, the bond energies, bars, balls and cards.

The prices come from the data set ionization-i1 (data/I1/ionization-i1). The other energies are those that the chapter prints.
"""

import importlib.util
import math
import os

import numpy as np

from chb.figlib import domains as dom
from chb.figlib import elements as el
from chb.figlib import models, tint

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("ionization_i1", os.path.join(HERE, "..", "..", "data", "I1", "ionization-i1", "fetch.py"))
_data = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_data)

GASES = ("He", "Ne", "Ar", "Kr", "Xe", "Rn")
EV = _data.read()                                       # eV for one particle
PRICE = {s: v * _data.EV for s, v in EV.items()}        # kJ/mol
UP, DOWN = el.role("heat in"), el.role("heat out")
PULL, PUSH, MARK = "#1D4ED8", "#B3471B", "#0F6868"
WRONG, GOLD = "#BE123C", "#F5C518"
TONE = {"He": "#D97706", "Ne": "#DC2626", "Ar": "#7C3AED", "Kr": "#2563EB", "Xe": "#0F766E", "Rn": "#4B5563", "O2": "#C30503"}
F2, CL2 = 158.0, 243.0                                  # kJ/mol, to open one mole of the halogen
XEF, KRF = 132.0, 49.0                                  # kJ/mol, one bond in the difluoride
BOND = 1.95                                             # the length of a stick in the drawings of domains.groups


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def say(c, x, y, words, pos="right", color="ink", size="footnotesize", gap=0, step=0.38):
    """Words at a point; a tuple is a small block of lines whose middle is at y."""
    rows = (words,) if isinstance(words, str) else words
    for i, w in enumerate(rows):
        c.text((x, y + step * ((len(rows) - 1) / 2 - i)), w, pos=pos, gap=gap, size=size, color=color)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.9, r=0.12):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width)


def rung(c, x, y, w, color="ink", width=1.6, dash="solid"):
    c.segment((x, y), (x + w, y), color=color, width=width, dash=dash)


def move(c, x, y0, y1, words="", pos="right", color=None, at=0.5, gap=4, width=1.9, size="footnotesize"):
    """An arrow from one height to the next, blue when energy goes in and brown when it comes out."""
    color = color or (UP if y1 > y0 else DOWN)
    c.arrow((x, y0), (x, y1), color=color, width=width)
    if words:
        c.text((x, y0 + at * (y1 - y0)), words, pos=pos, gap=gap, color=color, size=size)


def disc(x, y, r, a0=0, a1=360, n=73):
    t = np.radians(np.linspace(a0, a1, n))
    return [(x + r * math.cos(a), y + r * math.sin(a)) for a in t]


def ball(c, x, y, s, r, show="symbol", charge=0, size="footnotesize"):
    el.atom(c, (x, y), s, r=r, show=show, charge=charge, size=size)


def drop(c, x, y, angle, length=0.95, width=0.3, fill="accent", dots=True):
    """A lone pair as a flat drop from (x, y) at an angle in degrees, with its two electrons."""
    a = math.radians(angle)
    u = np.array([math.cos(a), math.sin(a)])
    tip, mid = np.array([x, y]) + 0.1 * u, np.array([x, y]) + (length - width) * u
    c.path(dom.outline(tip, mid, width), closed=True, fill=fill, color=None, opacity=0.3)
    c.path(dom.outline(tip, mid, width), closed=True, color="ink", width=0.6)
    if dots:
        n = np.array([-u[1], u[0]])
        for s in (-1, 1):
            c.circle(mid + 0.4 * s * width * n, 0.035, n=20, fill="ink", color=None)


def shape(c, at, places, ends, lone=(), turn=0.0, tilt=0.0, scale=1.0, centre="Xe", radii=(0.42, 0.3), length=1.15, bond=1.3, show=True):
    """A molecule in space: bonds along the unit vectors `places` to the atoms `ends`, and lone pairs along `lone`.
    From back to front."""
    zero = np.zeros(3)
    see = {"turn": turn, "tilt": tilt, "at": at, "scale": scale}
    parts = [dom.lobe(c, zero, d, see, length=length, width=0.34) for d in lone]
    flat = lambda p: np.array(at) + scale * models.view(np.asarray(p, float), turn, tilt)[:2]       # noqa: E731
    deep = lambda p: float(models.view(np.asarray(p, float), turn, tilt)[2])                        # noqa: E731
    for d, s in zip(places, ends, strict=True):
        d = np.asarray(d, float)
        parts.append((deep(0.5 * bond * d), lambda d=d: c.segment(flat(0.25 * d), flat((bond - 0.8 * radii[1]) * d), width=2.2, color="muted")))
        parts.append((deep(bond * d), lambda d=d, s=s: el.atom(c, flat(bond * d), s, r=scale * radii[1], show="symbol" if show else "none", size="footnotesize")))
    parts.append((0.0, lambda: el.atom(c, flat(zero), centre, r=scale * radii[0], show="symbol", size="footnotesize")))
    for _, draw in sorted(parts, key=lambda t: t[0]):
        draw()


def bars(c, x0, y0, rows, k, height=0.36, step=0.55, name=1.0, digits=0, size="footnotesize"):
    """Flat bars from the top down: (name, value, colour, words after the number). k is the length of one unit in cm."""
    for i, (label, value, colour, more) in enumerate(rows):
        y = y0 - i * step
        c.label((x0 - 0.15, y), label, pos="left", gap=0, size=size)
        c.polygon([(x0, y - height / 2), (x0 + k * value, y - height / 2), (x0 + k * value, y + height / 2), (x0, y + height / 2)],
                  fill=tint(colour, 0.35), color=colour, width=0.9)
        c.text((x0 + k * value, y), f"{value:.{digits}f}{more}", pos="right", gap=4, size=size)


def cloud(c, x, y, r, color="accent", pale=0.75):
    c.circle((x, y), r, fill=tint(color, pale), color=color, width=0.8)
