"""E4, Chapter 2: a wrong idea, the summary, the map, and the problems."""

import random

from _e4_01 import (
    AIR,
    BACK,
    CRUST,
    FILL,
    GREY,
    IRON,
    LINE,
    MARK,
    MELT,
    ROCK,
    SULFUR,
    arrow,
    card,
    cross,
    dot,
    left,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_02 import CLASS_OF, FOUR_AND_TWENTY, GOLD, HUE, WORD, element, factor, pot
from chb.figlib import FULL, figure


@figure("e4-02-error-rare-by-nature", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A cut house. Upstairs somebody stands in an empty room and says: there are no chairs in this house, with a red cross. A stair leads down to a cellar full of chairs. Below stands: upstairs is the crust, the cellar is the core.")
def error_rare(c):
    """E4, Chapter 2, fig:gds-error-rare."""
    page(c, FULL, 2.75)
    x0, x1, floor, bottom, top = 0.4, 8.7, 3.45, 1.0, 5.9
    rect(c, x0, floor, x1, top, colour=LINE, width=1.8, fill="#FBF6EC", layer=BACK)
    rect(c, x0, bottom, x1, floor, colour=LINE, width=1.8, fill="#D9D6D0", layer=BACK)
    c.path([(x0 - 0.3, top), (4.55, 6.85), (x1 + 0.3, top)], closed=True, color=LINE, width=1.4, fill="#B4553D", layer=BACK)
    # the person
    x = 2.3
    c.circle((x, 5.15), 0.24, fill="#E8C9A8", color=LINE, width=1.0, layer=FILL)
    c.segment((x, 4.9), (x, 4.15), color=LINE, width=2.4)
    for dx in (-0.22, 0.22):
        c.segment((x, 4.15), (x + dx, floor + 0.04), color=LINE, width=2.2)
    c.path([(x - 0.45, 5.05), (x, 4.7), (x + 0.45, 5.05)], color=LINE, width=2.0)
    # the stair
    pts = [(7.2, floor)]
    for k in range(6):
        pts += [(7.2 - 0.27 * k, floor - 0.4 * (k + 1)), (7.2 - 0.27 * (k + 1), floor - 0.4 * (k + 1))]
    c.path(pts, color="#7A5230", width=2.0, layer=MARK)
    for row in range(2):
        for k in range(6):
            px, py = 0.8 + 0.77 * k, 1.35 + 1.05 * row
            for p, q in (((px, py - 0.28), (px, py + 0.45)), ((px, py), (px + 0.36, py)), ((px + 0.36, py), (px + 0.36, py - 0.28))):
                c.segment(p, q, color=CRUST, width=1.7, layer=FILL)
    c.rounded_rect(9.2, 4.2, 13.35, 5.7, 0.15, color=GREY, width=1.0, fill="#ffffff", layer=FILL)
    c.segment((9.2, 4.9), (2.95, 5.15), color=GREY, width=0.9)
    left(c, 9.4, 4.95, ["“There are no chairs", "in this house.”"])
    cross(c, 12.75, 4.7, 0.22)
    left(c, 9.2, 2.75, ["upstairs = crust", "cellar = core"])
    says(c, 13.35, 0.4, "drawn")


@figure("e4-02-summary-four-companions", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four cards around the question: who else is there? Iron: holds oxygen badly, Ni, Au. Rock: holds oxygen hard, Al, U. Sulfur: loses little by the trade, Cu, Pb. Air: has no partner in the solid, N, Ar.")
def summary(c):
    """E4, Chapter 2, fig:gds-summary."""
    page(c, FULL, 2.75)
    for x, y, k, what, two in ((0.1, 4.25, "I", "holds oxygen badly", "Ni, Au"), (7.9, 4.25, "R", "holds oxygen hard", "Al, U"), (0.1, 0.95, "S", "loses little by the trade", "Cu, Pb"),
                               (7.9, 0.95, "A", "has no partner in the solid", "N, Ar")):
        card(c, x, y, x + 5.45, y + 2.45, colour=HUE[k], share=0.9)
        words(c, x + 2.72, y + 2.0, f"{WORD[k]} ({k})", colour=HUE[k])
        words(c, x + 2.72, y + 1.3, what)
        words(c, x + 2.72, y + 0.55, two)
        arrow(c, (6.72 + (0.62 if x > 5 else -0.62), 3.82 + (0.45 if y > 3 else -0.45)), (6.72 + (1.1 if x > 5 else -1.1), 3.82 + (0.95 if y > 3 else -0.95)))
    words(c, 6.72, 3.82, "Who else is there?")
    says(c, 13.35, 0.4, "drawn")


@figure("e4-02-map-of-lost-and-kept", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A table of 26 elements by class and by enrichment factor. Rock: U, Ba, Sr, Rb, K, W, Ti, Al, Na, Ca, Si, O kept; Mn, Mg partly lost; Cr nearly lost. Iron: Fe partly lost; Co, Au, Ni nearly lost. Sulfur: Pb kept; Cu, Ag, Zn partly lost; S nearly lost. Air: N and C nearly lost. Mg and Cr have a ring.")
def map_of(c):
    """E4, Chapter 2, fig:gds-map."""
    page(c, FULL, 3.4)
    starts, heads = (1.55, 7.6, 10.55), (("above 0.1:", "kept"), ("0.1 to 0.01:", "partly lost"), ("below 0.01:", "nearly lost"))
    for x, head, wide in zip(starts, heads, (5.8, 2.7, 2.7), strict=True):
        words(c, x + wide / 2, 8.05, head)
    y, placed = 7.0, 0
    for k, high in (("R", 1.95), ("I", 1.1), ("S", 1.1), ("A", 1.1)):
        rect(c, 0.1, y - high + 0.45, 13.35, y + 0.42, colour=None, width=0, fill=tint(HUE[k], 0.92), layer=BACK)
        left(c, 0.25, y - (high - 0.95) / 2 - 0.02, WORD[k], colour=HUE[k])
        mine = [e for e in (*FOUR_AND_TWENTY, "N", "C") if CLASS_OF[e][0] == k]
        for i, x in enumerate(starts):
            some = [e for e in mine if (factor(e) > 0.1, 0.01 < factor(e) <= 0.1, factor(e) <= 0.01)[i]]
            for j, e in enumerate(some):
                px, py = x + 0.42 + 0.84 * (j % 7), y - 0.9 * (j // 7) - (0.0 if len(some) > 7 or high < 1.5 else 0.45)
                element(c, px, py, e, 0.34, 0.33, letters=False)
                if e in ("Mg", "Cr"):
                    c.circle((px, py), 0.47, color=MELT, width=1.8, layer=MARK)
                placed += 1
            if not some:
                words(c, x + (2.9 if i == 0 else 1.35), y, "none", colour="mutedtext")
        y -= high + 0.12
    assert placed == 26
    c.circle((0.4, 1.0), 0.2, color=MELT, width=1.8, layer=MARK)
    left(c, 0.75, 1.0, "likes the rock, and yet much of it is missing in the crust")
    left(c, 0.1, 0.4, "hatched: the lists do not agree", colour="mutedtext")
    says(c, 13.35, 0.4, "computed")


@figure("e4-02-problem-a-clay", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two squares of 100 g with areas to scale. Fresh rock: aluminium 8.0, sodium 2.4, calcium 4.0, titanium 0.50, iron 5.0, rest 80.1. Clay: 16.0, 0.12, 0.40, 1.00, 9.0, rest 73.48.")
def clay(c):
    """E4, Chapter 2, fig:gds-problem-clay."""
    page(c, FULL, 2.75)
    side, y0 = 5.2, 0.95
    fresh = (("aluminium", 8.0, "8.0", AIR), ("iron", 5.0, "5.0", IRON), ("calcium", 4.0, "4.0", SULFUR), ("sodium", 2.4, "2.4", MELT), ("titanium", 0.5, "0.50", LINE))
    clays = (("aluminium", 16.0, "16.0", AIR), ("iron", 9.0, "9.0", IRON), ("calcium", 0.4, "0.40", SULFUR), ("sodium", 0.12, "0.12", MELT), ("titanium", 1.0, "1.00", LINE))
    for x0, title, parts, rest, colour in ((0.1, "100 g fresh rock", fresh, "80.1", "#B9B2A2"), (6.95, "100 g clay", clays, "73.48", "#D8B79A")):
        wide = 3.3
        high = side
        words(c, x0 + wide / 2, y0 + high + 0.35, title)
        y = y0 + high
        for i, (name, v, t, hue) in enumerate(parts):
            h = high * v / 100
            rect(c, x0, y - h, x0 + wide, y, colour=None, width=0, fill=tint(hue, 0.35), layer=FILL)
            spot = y0 + high - 0.3 - 0.62 * i
            c.path([(x0 + wide, y - h / 2), (x0 + wide + 0.35, spot)], color=GREY, width=0.7, layer=MARK)
            left(c, x0 + wide + 0.42, spot, f"{name}, {t} g")
            y -= h
        assert abs(sum(p[1] for p in parts) + float(rest) - 100) < 1e-9
        rect(c, x0, y0, x0 + wide, y, colour=None, width=0, fill=colour, layer=FILL)
        words(c, x0 + wide / 2, y0 + 1.9, ["the rest,", f"{rest} g"])
        rect(c, x0, y0, x0 + wide, y0 + high, colour=LINE, width=1.2)
    left(c, 0.1, 0.4, "the areas are to scale", colour="mutedtext")
    says(c, 13.35, 0.4, "invented")


@figure("e4-02-problem-how-much-metal", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two rows. All at once: a pot of melted stone with gold dots, all the metal runs through it and flows off below. In two halves: one half of the metal runs through and flows off, then the other half runs through the same stone and flows off.")
def how_much_metal(c):
    """E4, Chapter 2, fig:gds-problem-metal."""
    page(c, FULL, 3.0)

    def stage(x, y, drops, wide, seed, some, share):
        """A pot of stone with drops of metal in it and the metal that has flowed off below."""
        rng = random.Random(seed)
        pot(c, x, x + 2.6, [(y, y + 1.25, ROCK)], 0.1)
        for k in range(drops):
            px, py = x + 0.35 + 1.9 * (k % 4) / 3 + 0.02, y + 0.33 + 0.5 * (k // 4)
            c.circle((px, py), 0.17, fill=tint(IRON, 0.25), color=IRON, width=0.8, layer=MARK)
        if some:
            for k in range(10):
                dot(c, x + 0.2 + 0.24 * k + rng.uniform(-0.04, 0.04), y + 1.0 + rng.uniform(-0.1, 0.1) if k % 2 else y + 0.57 + rng.uniform(-0.04, 0.04), GOLD, 0.055)
        c.path([(x + 1.3, y - 0.12), (x + 1.3, y - 0.55)], arrow="->", color=IRON, width=1.8)
        rect(c, x + 1.3 - wide / 2, y - 1.05, x + 1.3 + wide / 2, y - 0.65, colour=IRON, width=0.9, fill=tint(IRON, 0.5), layer=FILL)
        left(c, x + 1.3 + wide / 2 + 0.15, y - 0.85, share)

    left(c, 0.1, 5.95, "all at once")
    left(c, 0.1, 2.75, "in two halves")
    stage(3.1, 5.35, 8, 2.0, 1, True, "all the metal")
    stage(3.1, 2.15, 4, 1.0, 1, True, "first half")
    arrow(c, (6.2, 2.75), (8.3, 2.75), width=1.8)
    words(c, 7.25, 3.1, "the same stone", colour="mutedtext")
    stage(8.7, 2.15, 4, 1.0, 3, False, "second half")
    words(c, 10.0, 3.03, "gold: ?")
    c.circle((9.0, 6.3), 0.17, fill=tint(IRON, 0.25), color=IRON, width=0.8, layer=MARK)
    left(c, 9.35, 6.3, "a drop of metal")
    dot(c, 9.0, 5.7, GOLD, 0.07)
    left(c, 9.35, 5.7, "gold")
    rect(c, 8.83, 4.95, 9.17, 5.25, colour=ROCK, width=0.8, fill=tint(ROCK, 0.68), layer=FILL)
    left(c, 9.35, 5.1, "melted stone")
    says(c, 13.35, 0.35, "drawn")


@figure("e4-02-problem-an-unknown-melt", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A pot with four layers and six elements. Gas: Ar. Melted stone: Al. Melted sulfide: Cu and Zn. Melted iron: Ni and Ti.")
def unknown_melt(c):
    """E4, Chapter 2, fig:gds-problem-melt."""
    page(c, FULL, 2.35)
    floors = (("gas", AIR, ("Ar",)), ("melted stone", ROCK, ("Al",)), ("melted sulfide", SULFUR, ("Cu", "Zn")), ("melted iron", IRON, ("Ni", "Ti")))
    pot(c, 2.4, 11.0, [(4.6 - 1.15 * i, 5.75 - 1.15 * i, f[1]) for i, f in enumerate(floors)])
    for i, (name, _, atoms) in enumerate(floors):
        y = 5.18 - 1.15 * i
        left(c, 2.8, y, name)
        for j, e in enumerate(atoms):
            c.circle((7.0 + 2.0 * j, y), 0.4, fill="#ffffff", color=LINE, width=1.2, layer=MARK)
            words(c, 7.0 + 2.0 * j, y, e)
    says(c, 13.35, 0.4, "invented")


