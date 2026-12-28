"""P9, Chapter 10: the events. A ketone in three views, a gas that calms, the cage, three streams of pairs, light at the door."""

import random

from _p9_10 import (
    BACK,
    FILL,
    FULL,
    GLASS,
    GREY,
    HEAT,
    INK,
    LIGHT,
    MARK,
    REACT,
    REF,
    UNKNOWN,
    WRONG,
    atom,
    bold,
    bond,
    card,
    dot,
    figure,
    heat,
    lines,
    math,
    np,
    page,
    ray,
    round_way,
    step,
    sun,
    tint,
    words,
)


def pair(c, x, y, gap, r=0.24):
    """Two radicals, blue and ochre, whose middles are gap apart. With no single electron shown they are bound."""
    for s, color in ((-1, UNKNOWN), (1, REF)):
        c.circle((x + s * gap / 2, y), r, fill=tint(color, 0.45), color=color, width=1.1, layer=MARK)


@figure("p9-10-three-views-a-ketone-breaks", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three panels. Left, sunlight falls on a closed glass tube that looks empty. Middle, an acetone molecule with its bond beside the C=O group open, and a single electron on each side. "
            "Right, energy against the length of the bond: a lower curve with a valley and an upper one without, with an arrow of light between them.")
def views(c):
    """fig:ktn-three-views."""
    page(c, 2.7)
    for x, t in ((0.15, "what you see"), (4.65, "what the molecules do"), (9.15, "what the symbols say")):
        card(c, x, 0.2, x + 4.15, 6.7, GREY, 0.97)
        words(c, x + 2.07, 6.3, bold(t))
    sun(c, 1.0, 5.2, 0.32)
    ray(c, (1.5, 4.8), (2.0, 4.35))
    ray(c, (1.05, 4.5), (1.5, 4.0))
    c.rounded_rect(1.0, 2.6, 3.7, 3.5, 0.42, fill="#F3F8FB", color=GLASS, width=1.8, layer=FILL)
    lines(c, 2.2, 1.75, ["a closed tube with a", "trace of a vapour:", "nothing to see"])
    x, y, r3 = 5.75, 3.9, math.sqrt(3) / 2
    bond(c, (x, y), (x + r3, y + 0.5), 1, (0.3, 0.2))
    bond(c, (x + r3, y + 0.5), (x + r3, y + 1.4), 2, (0.2, 0.2))
    atom(c, x - 0.05, y, "CH_3")
    atom(c, x + r3, y + 0.5, "C")
    atom(c, x + r3, y + 1.4, "O")
    dot(c, x + r3 + 0.27, y + 0.42)
    atom(c, x + 2.35, y - 0.15, "CH_3")
    dot(c, x + 1.93, y - 0.1)
    step(c, (x + 1.5, y - 0.55), (x + 2.1, y - 0.85), color=REACT)
    lines(c, 6.72, 1.75, ["the bond beside", "C=O opens: two", "single electrons"])
    x0, y0 = 9.6, 2.35
    step(c, (x0, y0), (x0, 5.85), width=1.1)
    step(c, (x0, y0), (13.1, y0), width=1.1)
    s = np.linspace(0.22, 3.2, 120)
    low = 2.0 * (1 - np.exp(-1.9 * (s - 0.75))) ** 2
    up = 2.0 + 1.05 * np.exp(-1.6 * (s - 0.75))
    for v, color in ((low, INK), (up, REACT)):
        c.path([(x0 + a, y0 + 0.2 + b) for a, b in zip(s, v, strict=True) if b < 3.2], color=color, width=1.6)
    ray(c, (x0 + 0.75, y0 + 0.25), (x0 + 0.75, y0 + 3.2))
    words(c, 11.3, 1.9, "length of the bond", color=GREY)
    lines(c, 11.25, 1.25, ["no valley above:", "the pieces slide apart"])
    words(c, 12.0, 5.55, "with light", color=REACT)
    words(c, 12.15, 3.1, "without light")
    words(c, x0 + 0.12, 6.0 - 0.1, "energy", "right", color=GREY)
    assert np.all(np.diff(up) < 0) and low.argmin() not in (0, len(low) - 1)


@figure("p9-10-a-gas-that-calms", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Four pictures from left to right. An excited molecule among small helium atoms with a bar of spare energy: high at first, lower after one hit, small after two hits, and none after more hits. The molecule is whole.")
def calm(c):
    """fig:ktn-calm. The moving form is interactive/a-gas-that-calms."""
    page(c, 2.6)
    rnd = random.Random(5)
    for k, (left, name) in enumerate(((44, "just excited"), (29, "one hit"), (14, "two hits"), (0, "at rest again"))):
        x = 0.2 + 3.33 * k
        card(c, x, 1.35, x + 3.05, 6.4, GREY, 0.97)
        h = 2.6 * left / 44
        c.segment((x + 2.35, 2.0), (x + 2.85, 2.0), color=INK, width=1.0)
        if h:
            c.polygon([(x + 2.4, 2.0), (x + 2.8, 2.0), (x + 2.8, 2.0 + h), (x + 2.4, 2.0 + h)], fill=tint(LIGHT, 0.5), color=LIGHT, width=0.9)
        for _ in range(5):
            c.circle((x + rnd.uniform(0.25, 2.0), rnd.uniform(4.75, 6.1)), 0.09, fill="white", color=INK, width=0.9)
        shake = left / 44
        px, py = x + 1.1, 3.3
        for a in (-1, 1):
            q = (px + a * 0.62, py - 0.32 + 0.1 * a * shake)
            bond(c, (px, py), q, 1, (0.1, 0.1))
            c.circle(q, 0.2, fill=tint(LIGHT, 0.4) if left else "#E5E7EB", color=LIGHT if left else GREY, width=1.0, layer=MARK)
        bond(c, (px, py), (px, py + 0.7), 2, (0.1, 0.1))
        c.circle((px, py), 0.2, fill=tint(LIGHT, 0.4) if left else "#E5E7EB", color=LIGHT if left else GREY, width=1.0, layer=MARK)
        c.circle((px, py + 0.72), 0.2, fill=tint(WRONG, 0.6), color=WRONG, width=1.0, layer=MARK)
        if k in (1, 2):
            c.circle((px - 0.62, py + 0.55), 0.09, fill="white", color=INK, width=0.9, layer=MARK)
            heat(c, (px - 0.7, py + 0.65), (px - 0.75, py + 1.6), HEAT, 3, 0.07)
        words(c, x + 1.52, 1.65, name)
    words(c, 0.3, 0.8, "bar: what the molecule has beyond the price of its bond", "right", color=LIGHT)
    words(c, 0.3, 0.3, "small rings: helium.  Wavy arrow: energy that leaves as motion", "right", color=GREY)


def cage(c, x, y, gap, open_at=False):
    """A pair in a ring of neighbours. gap: how far the two are apart. open_at: one place of the wall is free."""
    for k in range(9):
        a = math.tau * k / 9 + 0.2
        if open_at and k == 0:
            continue
        c.circle((x + 0.93 * math.cos(a), y + 0.93 * math.sin(a)), 0.3, fill="#E5E7EB", color=GREY, width=0.8, layer=FILL)
    pair(c, x, y, gap, 0.21)


@figure("p9-10-cage-in-a-liquid", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Two rows. In both, a molecule in a ring of neighbours takes a photon and opens. Upper row: the wall stays closed and the pair joins again. Lower row: a gap opens in the wall and one of the two leaves.")
def in_cage(c):
    """fig:ktn-cage."""
    page(c, 2.7)
    for y, end in ((5.1, "the old molecule"), (1.75, "two free radicals")):
        out = y < 3
        for x in (1.75, 5.2):
            cage(c, x, y, 0.36 if x < 3 else 0.62)
        ray(c, (0.1, y + 1.35), (1.35, y + 0.25))
        cage(c, 8.65, y, 0.62, open_at=out)
        if out:
            pair(c, 11.9, y, 1.9, 0.21)
            step(c, (9.55, y + 0.16), (10.4, y + 0.16), color=REACT)
        else:
            cage(c, 12.1, y, 0.36)
            step(c, (10.05, y), (10.7, y), color=INK)
        for x in (3.15, 6.6):
            step(c, (x, y), (x + 0.65, y))
        words(c, 12.0, y - 1.5, end, color=REACT if out else INK)
    words(c, 1.75, 3.6, "a photon")
    words(c, 5.2, 3.6, "the bond opens")
    words(c, 8.65, 0.25, "a gap in time")
    words(c, 8.65, 3.6, "bump after bump")


@figure("p9-10-check-cage", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three streams of 100 pairs. A: 48 get out to the right and 52 go back. B: 5 get out and 95 go back. C: 98 get out and 2 go back.")
def streams(c):
    """fig:ktn-check-cage."""
    page(c, 2.7)
    for y, name, out in ((5.75, "A", 48), (3.55, "B", 5), (1.35, "C", 98)):
        k = 1.5 / 100
        top, a = y + 0.75, out * k
        c.polygon([(1.3, y - 0.75), (5.4, y - 0.75), (5.4, top), (1.3, top)], fill=tint(LIGHT, 0.65), color=None, layer=BACK)
        t = np.linspace(0, 1, 30)
        s = 3 * t ** 2 - 2 * t ** 3
        c.polygon([*[(5.4 + 5.0 * u, top) for u in t], *[(5.4 + 5.0 * u, top - a) for u in t[::-1]]], fill=tint(REACT, 0.45), color=None, layer=BACK)
        c.polygon([*[(5.4 + 2.4 * u, top - a - 0.35 * v) for u, v in zip(t, s, strict=True)], *[(5.4 + 2.4 * u, y - 0.75 - 0.35 * v) for u, v in zip(t[::-1], s[::-1], strict=True)]], fill=tint(GREY, 0.6), color=None, layer=BACK)
        words(c, 0.7, y, bold(name))
        words(c, 3.3, y, "100 pairs are born")
        words(c, 10.55, top - a / 2, f"{out} get out", "right", color=REACT)
        words(c, 7.95, y - 1.05, f"{100 - out} close again", "right", color=GREY)


@figure("p9-10-light-only-at-the-door", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="Left, a door with a sign light: a photon opens a chlorine molecule into two atoms. Right of the door in the dark a wheel with two halves: a chlorine atom takes a hydrogen atom from RH, and the radical R takes a chlorine atom from the next molecule.")
def door(c):
    """fig:ktn-door."""
    page(c, 2.7)
    c.polygon([(5.0, 0.2), (13.3, 0.2), (13.3, 6.6), (5.0, 6.6)], fill="#E5E7EB", color=None, layer=BACK)
    c.polygon([(4.86, 0.2), (5.14, 0.2), (5.14, 2.5), (4.86, 2.5)], fill=REF, color=INK, width=0.8)
    c.polygon([(4.86, 4.3), (5.14, 4.3), (5.14, 6.6), (4.86, 6.6)], fill=REF, color=INK, width=0.8)
    words(c, 2.4, 6.2, bold("light: one photon"), color=LIGHT)
    words(c, 9.2, 6.2, bold("dark: turn after turn"))
    ray(c, (0.5, 5.4), (1.4, 4.0))
    atom(c, 1.9, 3.4, "Cl_2")
    step(c, (2.4, 3.4), (3.2, 3.4))
    atom(c, 3.75, 3.4, "2\\,Cl")
    dot(c, 4.15, 3.43)
    lines(c, 2.4, 1.6, ["the photon has 243 kJ/mol", "or more"])
    step(c, (4.4, 3.4), (6.6, 3.4), color=REACT)
    x, y, r = 9.2, 3.35, 1.45
    atom(c, x - r - 0.45, y, "Cl", INK)
    dot(c, x - r - 0.15, y + 0.03)
    atom(c, x + r + 0.3, y, "R", INK)
    dot(c, x + r + 0.55, y + 0.03)
    round_way(c, x, y, r, 160, 22, REACT)
    round_way(c, x, y, r, -20, -158, REACT)
    lines(c, x, y + 0.95, ["RH goes in,", "HCl comes out"])
    lines(c, x, y - 0.5, ["$\\mathrm{Cl_2}$ goes in,", "RCl comes out"])
    words(c, 9.2, 0.6, "R is a methyl radical, for example")
