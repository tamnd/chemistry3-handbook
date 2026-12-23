"""Shared by the figures of I1, Chapter 13: the numbers of the data set heavy-ones, photographs side by side, lines of words,
and a few small drawings. `say` stops the drawing when a printed number is not the computed one.
"""

import math

import numpy as np
from chb.figlib import elements as el
from chb.figlib import photo, tint
from chb.figlib import physics as ph

from _i1_08 import DOWN, MARK, STICK, UP, WRONG, _load, box, cross, model, page, rect, say, step

__all__ = ["DOWN", "MARK", "STICK", "UP", "WRONG", "box", "cross", "model", "page", "rect", "say", "step"]

_data = _load("heavy-ones")
HEAT, ION, NUMBER, MINED = _data.heats(), _data.ionization(), _data.numbers(), _data.mined()   # kJ/mol, and tonnes by year
speed, gamma, zinc_finger = _data.speed, _data.gamma, lambda: _data.read("zinc-finger.csv")
MERCURY, LEAD, TIN = (el.colour(s) for s in ("Hg", "Pb", "Sn"))
PALE = "#F4F6F8"
AIR = "#D9DDE3"


def words(c, x, y, text, pos="center", color="ink", gap=0, size="footnotesize", **kw):
    """One line of words at a place."""
    c.text((x, y), text, pos=pos, color=color, gap=gap, size=size, **kw)


def lines(c, x, y, rows, pos="center", dy=0.42, color="ink", size="footnotesize"):
    """Some lines of words, the first at the height y."""
    for i, row in enumerate(rows):
        words(c, x, y - i * dy, row, pos, color, size=size)


def tiles(c, names, x=0.0, top=None, width=4.3, gap=0.28):
    """Photographs of 4 to 3 side by side, their upper edge at `top`. Gives back the middles of the pictures and their low edge."""
    out = []
    for i, name in enumerate(names):
        p = photo.show(c, name, width, at=(x + i * (width + gap), top), bar=False, credit=False)
        out.append(x + i * (width + gap) + width / 2)
        low = top - p.photo.height * p.k
    return out, low


def frame(c, xr, yr, area, xticks=(), yticks=(), name="", **kw):
    """A graph with the name of its upright axis over it."""
    f = ph.Frame(c, xr, yr, box=area)
    f.axes("", "", "", "", xticks=xticks, yticks=yticks, over=0.15, **kw)
    if name:
        c.label((area[0] - 0.25, area[3] + 0.42), name, pos="right", gap=0, size="footnotesize")
    return f


def bust(c, x, y, h, fill="#EEF1F4"):
    """A head and a trunk from the front, h high, with the middle of the lower edge at (x, y). Gives back the places of the organs."""
    def q(u, v):
        return x + u * h, y + v * h

    half = [(0.0, 0.70), (0.075, 0.70), (0.08, 0.655), (0.25, 0.60), (0.29, 0.52), (0.29, 0.0)]
    c.polygon([q(u, v) for u, v in half] + [q(-u, v) for u, v in reversed(half)], fill=fill, color="muted", width=1.0)
    c.polygon([q(0.135 * math.cos(t), 0.835 + 0.165 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)], fill=fill, color="muted", width=1.0)
    return {"brain": q(0, 0.895), "lungs": [q(-0.115, 0.42), q(0.115, 0.42)], "kidneys": [q(-0.1, 0.13), q(0.1, 0.13)], "gut": q(0, 0.09)}


def oval(c, at, a, b, turn=0.0, **kw):
    """An oval with the half axes a and b."""
    u, v = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    c.polygon([(at[0] + a * math.cos(t) * u - b * math.sin(t) * v, at[1] + a * math.cos(t) * v + b * math.sin(t) * u)
               for t in np.linspace(0, 2 * math.pi, 49)[:-1]], **kw)


def fish(c, x, y, a, fill=AIR, left=False, width=0.9):
    """A fish of the length 2.6 a, its middle at (x, y)."""
    s = -1 if left else 1
    t = np.linspace(0, 2 * math.pi, 49)[:-1]
    c.polygon([(x - 0.8 * s * a, y), (x - 1.45 * s * a, y + 0.5 * a), (x - 1.3 * s * a, y), (x - 1.45 * s * a, y - 0.5 * a)], fill=fill, width=width)
    c.polygon([(x + s * a * math.cos(v), y + 0.45 * a * math.sin(v) * (1 - 0.25 * math.cos(v))) for v in t], fill=fill, width=width)
    c.circle((x + 0.62 * s * a, y + 0.1 * a), 0.07 * a, fill="ink", width=0.3)


def pans(c, x, y, tilt, arm=1.7, left="", right="", loads=None, drop=0.95, size="footnotesize"):
    """A balance on its pivot (x, y); tilt > 0 lowers the left pan. Gives back the middles of the two pans."""
    t = math.radians(tilt)
    ends = [(x - arm * math.cos(t), y - arm * math.sin(t)), (x + arm * math.cos(t), y + arm * math.sin(t))]
    c.polygon([(x, y), (x - 0.28, y - 1.75), (x + 0.28, y - 1.75)], fill=tint("muted", 0.5), width=0.8)
    c.segment(*ends, width=2.0)
    c.circle((x, y), 0.09, fill="ink", width=0.4)
    out = []
    for (u, v), name in zip(ends, (left, right), strict=True):
        for d in (-0.62, 0.62):
            c.segment((u, v), (u + d, v - drop), width=0.6, color="muted")
        c.segment((u - 0.72, v - drop), (u + 0.72, v - drop), width=2.0)
        out.append((u, v - drop))
        if name:
            words(c, u, v - drop - 0.28, name, size=size)
    return out


def light(nm):
    """A colour for light of one wavelength on the page, a mix between eight fixed colours; black outside 380 to 780 nm."""
    pieces = ((380, (0.45, 0, 0.55)), (440, (0.15, 0, 1)), (490, (0, 0.85, 1)), (510, (0, 0.9, 0.2)), (535, (0.2, 0.95, 0)), (580, (1, 0.95, 0)),
              (645, (1, 0, 0)), (780, (0.45, 0, 0)))
    if not 380 <= nm <= 780:
        return "#1F2328"
    for (a, p), (b, q) in zip(pieces, pieces[1:], strict=False):
        if a <= nm <= b:
            t = (nm - a) / (b - a)
            return "#" + "".join(f"{round(255 * (u + t * (v - u))):02X}" for u, v in zip(p, q, strict=True))
    raise ValueError(nm)
