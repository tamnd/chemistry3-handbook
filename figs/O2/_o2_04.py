"""Shared by the figures of Chapter 4 of O2: molecules in place, the dotted line of a cut, the thick new bond, and the marks of the rich and
the poor end. The canvas is in centimetres (_o2.page).

    d = sk(c, "pentan-2-ol", 3.0, 2.0)          # a record of structures/ with the middle of its drawing at (3, 2)
    cut(c, d, 3, 4)                             # a dotted line across the bond between the atoms 3 and 4 of the record
"""

import math

import numpy as np
from _o2 import CENTRE, IN, OUT, POOR, RICH, STRUT, backward, put, tint

from chb.figlib import elements, molecules
from chb.figlib.tikz import FILL, Canvas

GREY = "#6B7280"
WATER = "then water"


def rec(name):
    return molecules.structure(f"structures/{name}.yaml")


def sk(c, name, x, y, bond=0.6, left=False, **kw):
    """The skeleton of a record with its middle at (x, y), or with its left side at x. Gives the drawing."""
    m = rec(name)
    if not left:
        b = molecules.skeletal(Canvas(), m, (0.0, 0.0), bond, **kw).box
        x -= (b[2] - b[0]) / 2
    return put(c, lambda cc, p: molecules.skeletal(cc, m, p, bond, **kw), x, y)


def reagent(c, name, x, y, bond=0.6, left=False):
    """A carbon-metal reagent. A small one has the short letters MgBr behind the last carbon atom, for its bonds would hide between the letters."""
    if bond >= 0.66:
        return sk(c, name, x, y, bond, left, letters=(1,) if name == "methylmagnesium-bromide" else ())
    if name == "methylmagnesium-bromide":
        c.label((x + (0.75 if left else 0), y), r"\mathrm{CH_3{-}MgBr}", pos="center")
        return None
    m = rec(name)
    n = sum(a.symbol == "C" for a in m.atoms)
    own = any(a.symbol == "O" for a in m.atoms)
    step, rise = 0.866 * bond, 0.25 * bond
    wide = (0.55 if own else 0) + n * step + 0.75
    x0 = (x if left else x - wide / 2) + (0.55 if own else 0)
    way = [(x0 + k * step, y + (rise if k % 2 else -rise)) for k in range(n + 1)]
    end = np.array(way[-1])
    way[-1] = tuple(end - 0.12 * (end - way[-2]) / bond)
    if own:
        first = np.array((x0 - step, y + rise))
        c.label(first + [0.06, 0.02], r"\mathrm{HO}", pos="left", gap=0, color=elements.word_colour("O"))
        way = [tuple(first + 0.16 * (np.array(way[0]) - first) / bond), *way]
    c.path(way, color="ink", width=1.1)
    c.label(end + [-0.06, 0.02], r"\mathrm{MgBr}", pos="right", gap=0)
    return None


def rich_atom(name):
    """The number of the carbon atom that sits on the metal."""
    m = rec(name)
    k = next(i for i, a in enumerate(m.atoms) if a.symbol == "Mg")
    return 1 + next(j for j in m._near(k) if m.atoms[j].symbol == "C")


def ends(d, m, n):
    """The two ends of a bond without the room of the letters."""
    p, q = d.atom(m), d.atom(n)
    u = (q - p) / np.linalg.norm(q - p)
    r = [0.17 if k - 1 in d.boxes else 0.0 for k in (m, n)]
    return p + r[0] * u, q - r[1] * u


def cut(c, d, m, n, long=0.42, colour=OUT, words="", side=1, place=0.5):
    """A dotted line across the middle of a bond. words stand at its end on the left of the way from m to n, or on the right for side=-1. place is the part of the way from m to n."""
    p, q = ends(d, m, n)
    u = (q - p) / np.linalg.norm(q - p)
    v, o = side * np.array([-u[1], u[0]]), p + place * (q - p)
    c.segment(o - long * v, o + long * v, color=colour, width=1.7, dash="dotted")
    if words:
        disc(c, o + (long + 0.2) * v, words, colour)
    return o + long * v


def disc(c, p, words, colour=OUT, r=0.19):
    c.circle(p, r, color=colour, fill="white", width=0.9)
    c.text(p, words, color=colour, size="footnotesize")


def new(c, d, m, n, colour=IN):
    """The new bond, thick."""
    p, q = ends(d, m, n)
    c.segment(p, q, color=colour, width=2.6)


def sign(c, p, rich=True, r=0.125):
    """The mark of the rich end, a minus in red, or of the poor end, a plus in blue."""
    colour = RICH if rich else POOR
    x, y = p
    c.circle((x, y), r, color=colour, width=0.9, fill=tint(colour, 0.85))
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=colour, width=1.0)
    if not rich:
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color=colour, width=1.0)


def halo(c, p, colour=CENTRE, r=0.25):
    """A pale spot behind an atom."""
    c.circle(p, r, color=None, fill=tint(colour, 0.78), layer=FILL)


def band(c, d, atoms, colour, r=0.24):
    """A pale band behind the atoms of a piece; atoms are numbers of the record, and each bond between two of them is covered."""
    atoms = set(atoms)
    for n in atoms:
        c.circle(d.atom(n), r, color=None, fill=tint(colour, 0.8), layer=FILL)
    for b in d.mol.bonds:
        if {b.a + 1, b.b + 1} <= atoms:
            p, q = d.at[b.a], d.at[b.b]
            u = (q - p) / np.linalg.norm(q - p)
            n = r * np.array([-u[1], u[0]])
            c.polygon([p + n, q + n, q - n, p - n], color=None, fill=tint(colour, 0.8), layer=FILL)


def plus(c, x, y):
    c.text((x, y), "$+$")


def go(c, x, y, long=1.3, above="", below="", colour="ink"):
    """The arrow of a reaction from x to the right."""
    c.arrow((x, y), (x + long, y), color=colour, width=0.9)
    for words, pos in ((above, "above"), (below, "below")):
        if words:
            c.text((x + long / 2, y), STRUT + words if not words.startswith("$") else words, pos=pos, gap=2, size="footnotesize")


def say(c, x, y, words, colour="ink", pos="center", size=""):
    c.text((x, y), words if words.startswith("$") else STRUT + words, color=colour, pos=pos, gap=0, size=size)


def tag(c, letter, x, y, colour="ink"):
    say(c, x, y, r"\textbf{" + letter + "}", colour)


def field(c, x0, y0, x1, y1, colour="light", fill="white", width=0.8):
    c.rounded_rect(x0, y0, x1, y1, 0.14, color=colour, width=width, fill=fill)


def hydride(c, x, y, colour=IN):
    """A hydrogen atom with its pair and its minus."""
    c.label((x, y), r"\mathrm{H}", pos="center", color=colour)
    for s in (-0.055, 0.055):
        c.circle((x - 0.22, y + s), 0.028, color=colour, fill=colour, width=0.2)
    c.label((x + 0.21, y + 0.14), r"\scriptstyle -", pos="center", color=colour)


def hydrogen(c, p, way):
    """The hydrogen atom at the carbon atom with OH, and the third cut across its bond."""
    x, y = p
    c.segment((x, y), (x, y + 0.86 * way), color="ink", width=1.1)
    c.label((x, y + 1.02 * way), r"\mathrm{H}", pos="center")
    c.segment((x - 0.22, y + 0.6 * way), (x + 0.22, y + 0.6 * way), color=OUT, width=1.7, dash="dotted")
    disc(c, (x + 0.42, y + 0.62 * way), "3")


def giver(c, name, x, y, bond=0.5, left=False, **kw):
    """One giver of the deck: a carbon-metal reagent by its record, or "mild hydride" as its letters."""
    if name == "mild hydride":
        hydride(c, x + (0.35 if left else 0), y)
        return None
    return reagent(c, name, x, y, bond, left, **kw)


def phenyls(c, d, atoms, words=r"\mathrm{Ph}"):
    """Letters at the ends of the short lines that stand for the rest of a molecule: `Ph` on phosphorus, or `R`."""
    for n in atoms:
        i = n - 1
        j = d.mol._near(i)[0]
        u = (d.at[i] - d.at[j]) / np.linalg.norm(d.at[i] - d.at[j])
        wide = 0.2 if "Ph" in words else 0.13
        c.label(d.at[i] + u * (0.13 + (wide - 0.1) * abs(u[0])), words, pos="center")


def flat(c, x, y, right, back, front, colour=GREY, long=1.0, plate=True):
    """A flat C=O group seen from the front and a little from above, on its plate: the oxygen atom at the right, one group at the back left and one at
    the front left. Each of back and front is the words of the group. From above the way right, back, front goes round against the clock."""
    a, b, d = (x + long, y), (x - 0.62 * long, y + 0.42 * long), (x - 0.72 * long, y - 0.44 * long)
    if plate:
        c.polygon([(x - 1.75 * long - 0.4, y - 0.78 * long), (x + 1.25 * long, y - 0.78 * long), (x + 1.75 * long, y + 0.78 * long), (x - 1.25 * long - 0.4, y + 0.78 * long)],
                  color=colour, width=0.8, fill=tint(colour, 0.85), layer=FILL)
    for s in (-0.045, 0.045):
        c.segment((x + 0.06, y + s), (a[0] - 0.17, y + s), color="ink", width=1.1)
    c.segment((x, y), b, color="ink", width=1.1)
    c.segment((x, y), d, color="ink", width=1.6)
    c.label(a, right, pos="center", color="ink")
    c.label((b[0] - 0.06, b[1]), back, pos="left", gap=1, color="ink")
    c.label((d[0] - 0.06, d[1]), front, pos="left", gap=1, color="ink")


def slab(c, x, y, w, h, colour, words="", ink=None, lean=0.0):
    """A flat thing seen from the side: a leaning four-sided plate with words on it."""
    c.polygon([(x - w / 2 - lean, y - h / 2), (x + w / 2 - lean, y - h / 2), (x + w / 2 + lean, y + h / 2), (x - w / 2 + lean, y + h / 2)], color=colour, width=0.9,
              fill=tint(colour, 0.8))
    if words:
        say(c, x, y, words, ink or colour, size="footnotesize")


def hill(p, q, top, n=60, at=0.5):
    """The curve from the valley p over a pass of the height top to the valley q, flat at all three. at is the place of the pass."""
    x0, y0 = p
    x1, y1 = q
    m = x0 + at * (x1 - x0)
    up = [(x0 + (m - x0) * t, y0 + (top - y0) * (1 - math.cos(math.pi * t)) / 2) for t in np.linspace(0, 1, n)]
    down = [(m + (x1 - m) * t, top + (y1 - top) * (1 - math.cos(math.pi * t)) / 2) for t in np.linspace(0, 1, n)]
    return up + down[1:]


__all__ = ["GREY", "WATER", "backward", "band", "cut", "disc", "ends", "field", "flat", "giver", "go", "halo", "hill", "hydride", "hydrogen", "new", "phenyls", "plus", "put", "reagent",
           "rec", "rich_atom", "say", "sign", "sk", "slab", "tag"]
