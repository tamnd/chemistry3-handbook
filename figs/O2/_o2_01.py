"""Shared by the figures of Chapter 1 of O2: acyl compounds with a letter R, a chain that goes on, molecules in place, and the marks of the
neighbours of C=O. The canvas is in centimetres (_o2.page)."""

import math
from dataclasses import replace

import numpy as np
from _o2 import CENTRE, IN, STRUT, put, tint

from chb import mechanism
from chb import molecule as mo
from chb.figlib import elements, models, molecules
from chb.figlib.tikz import FILL, Canvas

S3 = math.sin(math.pi / 3)
GREY = "#6B7280"


def ink(symbol):
    """The colour of the letters of an element."""
    return elements.word_colour(symbol)


def shape(name, smiles, xy):
    """A molecule or a piece of a chain that only this figure needs, with its places by hand."""
    return mo.molecule({"id": name, "name": name, "smiles": smiles, "layout": {"xy": xy}})


def mol(c, name, x, y, bond=0.62, **kw):
    """A record of structures/ with the middle of its drawing at (x, y)."""
    return middle(c, molecules.structure(f"structures/{name}.yaml"), x, y, bond, **kw)


def middle(c, m, x, y, bond=0.62, **kw):
    """A molecule with the middle of its box at (x, y)."""
    b = molecules.skeletal(Canvas(), m, (0.0, 0.0), bond, **kw).box
    return put(c, lambda cc, p: molecules.skeletal(cc, m, p, bond, **kw), x - (b[2] - b[0]) / 2, y)


def acyl(c, x, y, right=("Cl", "Cl"), left="R", bond=0.72, shade=False, colour="ink"):
    """R-C(=O)-X with the carbon atom of C=O at (x, y). right is (what is written, the element that gives the colour); it may be
    None for a free place. Gives the places of C, O, the left end and the right end."""
    C, O = np.array([x, y]), np.array([x, y + bond])
    a, b = np.array([x - S3 * bond, y - bond / 2]), np.array([x + S3 * bond, y - bond / 2])
    if shade:
        box(c, C, O)
    for s in (-0.045, 0.045):
        c.segment((x + s, y), (x + s, y + bond - 0.2), color=colour, width=0.9)
    c.label(O, "\\mathrm{O}", pos="center", color=ink("O"))
    for end, what in ((a, (left, "C")), (b, right)):
        u = (end - C) / np.linalg.norm(end - C)
        if what is None:
            c.segment(C, end, color=GREY, width=0.9, dash="dashed")
            continue
        words, element = what
        if words:
            stop = end - 0.2 * u
            c.segment(C, stop, color=colour, width=0.9)
            wide = 0.14 * (len(words.replace("_", "").replace("{", "").replace("}", "")) - 1)
            side = 1 if end is b else -1
            if wide:
                c.label((end[0] - side * 0.12, end[1]), f"\\mathrm{{{words}}}", pos="right" if side == 1 else "left", gap=0, color=ink(element))
            else:
                c.label(end, f"\\mathrm{{{words}}}", pos="center", color=ink(element) if element != "C" else "ink")
        else:
            c.segment(C, end, color=colour, width=0.9)
    return C, O, a, b


def box(c, p, q, r=0.27, colour=CENTRE):
    """A shaded band round two atoms."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    t0 = math.atan2(n[1], n[0])
    pts = [q + r * np.array([math.cos(t0 - t), math.sin(t0 - t)]) for t in np.linspace(0, math.pi, 24)]
    pts += [p + r * np.array([math.cos(t0 + math.pi - t), math.sin(t0 + math.pi - t)]) for t in np.linspace(0, math.pi, 24)]
    c.path(pts, color=colour, width=0.8, closed=True, fill=tint(colour, 0.85))


def wavy(c, p, q, waves=3, high=0.07, colour=GREY):
    """A chain that goes on from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    t = np.linspace(0, 1, 16 * waves + 1)
    u = q - p
    n = np.array([-u[1], u[0]]) / np.linalg.norm(u)
    c.path([p + s * u + high * math.sin(2 * math.pi * waves * s) * n for s in t], color=colour, width=1.0)


def tag(c, letter, x, y):
    """The letter of a molecule in a problem."""
    c.text((x, y), r"\textbf{" + letter + "}", color="ink")


def say(c, x, y, words, colour="ink", pos="center"):
    c.text((x, y), STRUT + words, color=colour, pos=pos, gap=0)


def fewer(record, k, keep=None, arrows=None):
    """The record with only some arrows in its state k: keep has their numbers from 0, or arrows is a list of (from, to)."""
    states = list(record.states)
    some = [states[k - 1].arrows[i] for i in keep] if arrows is None else [mechanism.Arrow(tuple(a), tuple(b)) for a, b in arrows]
    states[k - 1] = replace(states[k - 1], arrows=some)
    return replace(record, states=states)


def frame(c, record, k, x, y, pin, bond=0.9, shade=(), new=(), **kw):
    """The state k of a mechanism with its left edge at x and the atom pin at the height y. shade is a list of (colour, atoms, ...) for a
    pale band behind neighbours, new a list of (atom, atom, colour) for a bond that is drawn thick. Gives the place of each atom of the
    record, and the right edge."""
    trial = Canvas()
    d = molecules.state(trial, record, k, (0.0, 0.0), bond=bond, **kw)
    index = record.states[k - 1].index
    x0, x1, _, _ = trial.bbox()
    at = np.array([x - x0, y - d.atom(index[pin] + 1)[1]])
    place = lambda n: d.atom(index[n] + 1) + at
    for colour, *atoms in shade:
        band(c, [place(n) for n in atoms], colour)
    molecules.state(c, record, k, tuple(at), bond=bond, **kw)
    for a, b, colour in new:
        p, q = place(a), place(b)
        u = (q - p) / np.linalg.norm(q - p)
        r = [0.21 if index[n] in d.boxes else 0.0 for n in (a, b)]
        c.segment(p + r[0] * u, q - r[1] * u, color=colour, width=2.4)
    return place, x1 + at[0]


def band(c, places, colour, r=0.27):
    """A pale band behind atoms that are neighbours."""
    for p in places:
        c.circle(p, r, color=None, fill=tint(colour, 0.82), layer=FILL)
    for p, q in zip(places, places[1:], strict=False):
        u = (q - p) / np.linalg.norm(q - p)
        n = r * np.array([-u[1], u[0]])
        c.polygon([p + n, q + n, q - n, p - n], color=None, fill=tint(colour, 0.82), layer=FILL)


def sticks(c, places, bonds, words, at, turn, tilt, scale):
    """A molecule in space as sticks. places is {name: (x, y, z)} in angstroms with y up, bonds is [(name, name, order)], and the order 3 is a new
    bond in blue. words is {name: letters} for the atoms that show them. What is behind is drawn first. Gives the way from a place to the page."""
    see = lambda v: np.asarray(at, float) + scale * models.view(np.asarray(v, float), turn, tilt)[:2]
    deep = lambda v: models.view(np.asarray(v, float), turn, tilt)[2]
    for a, b, order in sorted(bonds, key=lambda e: deep(places[e[0]]) + deep(places[e[1]])):
        p, q = see(places[a]), see(places[b])
        u = (q - p) / np.linalg.norm(q - p)
        n = np.array([-u[1], u[0]])
        p, q = p + (0.22 if a in words else 0) * u, q - (0.22 if b in words else 0) * u
        for s in (-0.05, 0.05) if order == 2 else (0,):
            c.segment(p + s * n, q + s * n, color=IN if order == 3 else "ink", width=2.4 if order == 3 else 1.3)
    for name, letters in words.items():
        q = see(places[name])
        if len(letters) == 1:
            c.label(q, f"\\mathrm{{{letters}}}", pos="center", color=IN if letters == "H" else ink(letters[0]))
        else:
            c.label(q - (0.13, 0), f"\\mathrm{{{letters}}}", pos="right", color=ink(letters[0]), gap=0)
    return see


def petal(c, p, q, r, colour=CENTRE, filled=True, dash="solid"):
    """One lobe of a cloud, with its point at p and its round end at q; r is half of its width."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = q - p
    n = np.array([-u[1], u[0]]) / np.linalg.norm(u)
    s = np.linspace(0, 2 * math.pi, 60)
    along, across = (1 - np.cos(s)) / 2, np.sin(s) * (1 - np.cos(s)) / 2 / 0.65
    c.path([p + a * u + r * b * n for a, b in zip(along, across, strict=True)], color=colour, width=0.8, closed=True, dash=dash,
           fill=tint(colour, 0.68) if filled else "white")


def edge(c, x, y, length=1.5, names=True):
    """Methanal seen from the edge: C at (x, y), O on the right, the two H atoms behind each other on the left. The plane is a dashed line."""
    c.segment((x - 1.25, y), (x + length + 0.55, y), color=GREY, width=0.7, dash="dashed")
    c.segment((x - 0.7, y), (x, y), color="ink", width=1.2)
    for s in (-0.05, 0.05):
        c.segment((x, y + s), (x + length, y + s), color="ink", width=1.0)
    for q, r, name, light in ((x - 0.7, 0.15, "H", "white"), (x, 0.2, "C", "white"), (x + length, 0.2, "O", "white")):
        c.circle((q, y), r, color="ink", width=0.8, fill=light)
        if names:
            c.label((q, y), f"\\scriptstyle\\mathrm{{{name}}}", pos="center", color=ink(name) if name != "C" else "ink", gap=0)


__all__ = ["GREY", "S3", "acyl", "band", "box", "edge", "fewer", "frame", "ink", "middle", "mol", "petal", "say", "shape", "sticks", "tag", "wavy"]
