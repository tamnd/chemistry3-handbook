"""Shared by the pictures of the first and the last pages of S1: a card with a sign, a tick, a cross, a shopping basket, a paper with lines, and the word cards of the picture dictionary."""

import numpy as np
from _s1 import CM, INK, WATER, WATER_EDGE, Art, bowl, box, card, drop, flat, hoops, jug, lens, oval, page, person, sieve, spline, table, teddy, thing, tube
from _s1_02 import NINE
from _s1_02 import cup as glazed_cup
from _s1_03 import bark, bent_card, cushion, finger, sock, tile
from _s1_04 import coat
from _s1_05 import cat, frame, ghost, shine
from _s1_06 import floats, lie, tub
from _s1_07 import can, magnet
from _s1_08 import towel_move
from _s1_09 import block, heap, pool, tray, view

from chb.figlib import FULL

YES, NO, EDGE = "#E9F4E4", "#FBE6E2", "#C9B99C"
THING = {"wood": "spoon", "metal": "pan", "plastic": "bucket", "glass": "glass", "paper": "book", "cloth": "shirt", "rubber": "boot", "stone": "stone"}


def tick(a):
    """A green tick, 1 unit wide, with its middle at (0, 0)."""
    a.stroke([(-0.5, 0.0), (-0.15, -0.38), (0.5, 0.45)], "#2E7D43", 5, soft=False)


def cross(a):
    """A red cross, 0.8 units wide, with its middle at (0, 0)."""
    for s in (-1, 1):
        a.stroke([(-0.4, -0.4 * s), (0.4, 0.4 * s)], "#C0392B", 6, soft=False)


def shopping(a):
    """A small basket, 1 unit wide, that says: this one is to buy."""
    a.stroke([(-0.36, 0.5), (-0.2, 1.0), (0.2, 1.0), (0.36, 0.5)], "#7A4B22", 2.4)
    a.shape(np.array([(-0.5, 0.55), (0.5, 0.55), (0.38, 0.0), (-0.38, 0.0)]), "#E0A860", "#7A4B22", 1.2)
    for y in (0.2, 0.37):
        a.stroke([(-0.44, y), (0.44, y)], "#7A4B22", 0.9, soft=False)


def lines(a, x0, x1, ys, color="#9AA3AF", width=1.4):
    """Straight empty lines from x0 to x1 at the heights ys."""
    for y in ys:
        a.stroke([(x0, y), (x1, y)], color, width, soft=False)


def towelling(a, x0, y0, x1, y1):
    """A flat piece of an old yellow towel, with two white bands."""
    a.shape(box(x0, y0, x1, y1, 0.05), "#F6C93C", None)
    h = y1 - y0
    for q in (0.16, 0.74):
        a.shape(box(x0, y0 + q * h, x1, y0 + (q + 0.1) * h, 0.01), "#FFFFFF", None)
    for q in np.arange(x0 + 0.14, x1 - 0.05, 0.16):
        a.stroke([(q, y0 + 0.32 * h), (q, y0 + 0.68 * h)], "#D9A51E", 0.9, soft=False)
    a.shape(box(x0, y0, x1, y1, 0.05), "none", "#8A6410", 1.3)


def grid(c, n, per, height, gap=0.16, words=(), fills=None):
    """n cards, `per` in a row, that fill a page FULL wide and this many inches high. Gives for each card its box and its Art."""
    page(c, FULL, height)
    rows = -(-n // per)
    w, h = (CM * FULL - 0.1 - gap * (per - 1)) / per, (CM * height - 0.1 - gap * (rows - 1)) / rows
    out = []
    for k in range(n):
        x, y = 0.05 + (w + gap) * (k % per), 0.05 + (h + gap) * (rows - 1 - k // per)
        out.append(((x, y, x + w, y + h), card(c, x, y, x + w, y + h, words[k] if words else "", fill=fills[k] if fills else "#FFFFFF")))
    return out


def material(a, name):
    """One thing of each of the nine materials."""
    if name == "pottery":
        glazed_cup(a.sub((-0.1, 0.35), 1.1), name)
    elif name == "wood":
        thing(a.sub((-0.95, 0.35), 1.0, turn=-52), "spoon", name)
    elif name == "metal":
        thing(a.sub((-0.45, 0.6), 1.0), "pan", name)
    else:
        thing(a.sub((0, 0.45 if name in ("stone", "paper", "glass") else 0.05), 1.05 if name == "glass" else 1.0), THING[name], name)


def _window(c, b, kind):
    x, y = (b[0] + b[2]) / 2, b[1] + 1.22
    a = Art(c)
    frame(a, x - 0.85, y, x + 0.85, y + 1.25, kind)
    if kind == "clear":
        cat(Art(c, (x - 0.08, y + 0.03), 0.4))
        shine(a, x - 0.85, y, x + 0.85, y + 1.25)
    elif kind == "cloudy":
        ghost(c, lambda pen: cat(Art(pen, (x - 0.08, y + 0.1), 0.35)), soft=8)


def word(c, b, a, w):
    """The picture of a word of the dictionary on its card: b is the box of the card, and a is the Art that card() gave."""
    x, y = (b[0] + b[2]) / 2, b[1]
    if w in NINE:
        material(a, w)
    elif w == "thing":
        glazed_cup(a.sub((-0.7, 0.2), 1.0), "pottery")
        finger(a.sub((0.55, 0.9), 0.48))
    elif w == "material":
        for p, m, t in (((-0.95, 0.9), "wood", 8), ((0.95, 0.9), "metal", -8), ((0, 0.45), "cloth", 0)):
            thing(a.sub(p, 0.95, turn=t), "swatch", m)
    elif w == "clue":
        a.made(box(-1.5, 0.3, 1.1, 2.3, 0.05), "wood", 90, step=0.8)
        p = a.T((0.1, 1.45))[0]
        r = 0.62 * a.size
        a.made(oval((0.1, 1.45), 0.62, 0.62), "wood", 90, step=1.6, seed=4)
        lens(c, p, r)
    elif w == "hard":
        thing(a.sub((0, 0.2)), "stone", "stone")
        finger(a.sub((0.35, 1.3), 0.42), nail=True)
    elif w == "soft":
        cushion(a.sub((-0.1, 0.4), 0.85), 0.35)
        finger(a.sub((-0.1, 1.12), 0.46))
    elif w == "bendy":
        bent_card(a.sub((0.05, 0.6), 0.8), 1.3, 0.8)
    elif w == "stiff":
        thing(a.sub((-0.95, 0.35), 1.0, turn=-52), "spoon", "wood")
    elif w == "stretchy":
        sock(a.sub((-1.3, 1.2), 0.75), 1.55)
    elif w == "rough":
        bark(a, -1.0, 0.25, 1.0, 2.25)
    elif w == "smooth":
        tile(a, -1.0, 0.25, 1.0, 2.25)
    elif w == "waterproof":
        left, right = (-1.7, 1.6), (1.7, 1.6)
        coat(teddy(c, (x, y + 0.9), 0.38, left, right, sit=False), "raincoat", left, right)
        for dx, dy in ((-1.35, 1.5), (-1.1, 2.3), (-0.75, 1.2), (1.0, 2.25), (1.3, 1.45), (0.8, 1.15)):
            Art(c).stroke([(x + dx, y + dy), (x + dx - 0.1, y + dy + 0.34)], "#5B97BE", 1.9, soft=False)
    elif w == "soak up":
        flat(a.sub((0, 1.0)), "kitchen paper", 1.5)
        a.shape(oval((0.05, 1.0), 0.95, 0.24), WATER, WATER_EDGE, 1.0, opacity=0.8)
        for q in ((-0.5, 0.35), (0.05, 0.22), (0.6, 0.35)):
            drop(a, q, 0.13)
        drop(a, (0.05, 1.75), 0.17)
    elif w in ("clear", "cloudy", "dark"):
        _window(c, b, "wood" if w == "dark" else w)
    elif w in ("float", "sink"):
        with tub(c, x, y + 0.9, 1.3, 1.75, 0.7) as (top, low):
            if w == "float":
                floats(c, "apple", x, top, 0.55)
            else:
                lie(c, "stone", (x, low + 0.04), 0.5)
    elif w in ("pull", "no pull"):
        near = w == "pull"
        can(a.sub((-0.5 if near else -0.95, 0.25), 0.95), "steel" if near else "aluminium")
        magnet(a.sub((0.62 if near else 1.25, 1.4), 0.85, turn=-90))
    elif w in ("squash", "bend", "twist", "stretch"):
        towel_move(a.sub((0, 1.3), 0.82), w)
    elif w == "runny":
        tray(a.sub((0, 0.9), 1.45))
        pool(a.sub((0, 0.92)), 0.95)
    elif w == "grain":
        p = (x - 0.25, y + 2.08)
        view(c, p, 0.6, "sand", n=5, size=0.38)
        lens(c, p, 0.6)
    elif w == "lump":
        tray(a.sub((0, 0.75), 1.45))
        block(a, (0, 1.1), (0.95, 0.95, 0.8), 40, fill="#FFEBC8", line="#A5835A")
    elif w == "powder":
        tray(a.sub((0, 0.75), 1.45))
        heap(a.sub((0, 0.7)), "powder", 0.95)
    else:
        raise ValueError(f"_s1_00.word: no picture for {w}")


def dictionary(c, height, words, per=4):
    """A page of word cards."""
    for (b, a), w in zip(grid(c, len(words), per, height, words=words), words, strict=True):
        word(c, b, a, w)


__all__ = ["CM", "EDGE", "INK", "NO", "WATER", "WATER_EDGE", "YES", "Art", "bowl", "box", "coat", "cross", "dictionary", "glazed_cup", "grid", "hoops", "jug", "lines", "material",
           "oval", "page", "person", "shopping", "sieve", "spline", "table", "teddy", "thing", "tick", "towelling", "tube"]
