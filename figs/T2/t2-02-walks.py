"""T2, Chapter 2, the pictures of the second section: trains, layers, the card of the three laws and the balance of a slice."""

from _t2 import says
from _t2_02 import (AMBER, BACK, BLUE, FULL, GREY, MOMENTUM, STILL, dot, flux, gap, hatch, page, person, random, rect, tint, words)

from chb.figlib import figure


@figure("t2-02-coins-between-two-trains", size=(FULL, 2.7), kind="drawing",
        alt="Two trains side by side, seen from above. The fast one has a long arrow of 6 metres in a second, the slow one 4. People go over "
            "in both directions. The slow train is pushed on, the fast one is held back.")
def trains(c):
    page(c, FULL, 2.7)
    for y, v, name in ((4.35, 6, "fast train"), (1.35, 4, "slow train")):
        for k in range(3):
            rect(c, 0.5 + 2.9 * k, y, 3.2 + 2.9 * k, y + 1.2, colour=GREY, fill=GREY, k=0.88, width=1.1)
            if k:
                c.segment((0.3 + 2.9 * k, y + 0.6), (0.5 + 2.9 * k, y + 0.6), color=GREY, width=2.2)
        c.arrow((9.35, y + 0.6), (9.35 + 0.45 * v, y + 0.6), color="ink", width=1.8)
        words(c, 9.4, y + 1.05, f"{name}, {v} m/s", pos="right")
    for x, y0, y1 in ((1.3, 4.55, 2.35), (4.9, 4.55, 2.35), (2.5, 2.05, 4.15), (6.75, 2.05, 4.15)):
        down = y0 > y1
        person(c, x, 4.5 if down else 1.5, 0.85)
        c.arrow((x + 0.35, 4.75 if down else 2.15), (x + (1.05 if down else 0.8), 2.7 if down else 4.25), color="ink", width=1.0, dash="dashed")
    flux(c, (8.35, 4.2), (8.35, 2.7), "momentum", width=2.4)
    words(c, 8.55, 3.45, "momentum", pos="right", colour=MOMENTUM)
    c.arrow((1.0, 0.75), (2.3, 0.75), color=MOMENTUM, width=1.6)
    words(c, 2.5, 0.75, "pushed on", pos="right", colour=MOMENTUM)
    c.arrow((2.3, 6.2), (1.0, 6.2), color=MOMENTUM, width=1.6)
    words(c, 2.5, 6.2, "held back", pos="right", colour=MOMENTUM)


@figure("t2-02-momentum-crosses-the-slice", size=(FULL, 2.6), kind="particles",
        alt="A fast layer above a slow layer, both full of molecules. Two molecules go down and two go up. The ones from above carry long "
            "arrows to the right, the ones from below short arrows. A thick arrow says that momentum goes down.")
def crosses(c):
    page(c, FULL, 2.6)
    rng = random.Random(7)
    go = {(2.4, 0): -1, (6.0, 0): -1, (4.2, 1): 1, (7.8, 1): 1}
    for low, y, v, name in ((0, 3.5, 1.15, "fast layer"), (1, 1.0, 0.45, "slow layer")):
        rect(c, 0.5, y, 9.2, y + 2.5, colour=tint(BLUE, 0.4), fill=BLUE, k=0.93 if low else 0.84, width=0.7, layer=BACK)
        words(c, 9.5, y + 1.6, name, pos="right")
        c.arrow((9.55, y + 1.1), (9.55 + 2.2 * v, y + 1.1), color="ink", width=1.8)
        spots = [(0.95 + 0.9 * i + rng.uniform(-0.1, 0.1), y + (1.9 if not low else 0.6) + rng.uniform(-0.18, 0.18)) for i in range(8)]
        for px, py in spots:
            dot(c, px, py, 0.11, BLUE)
            c.arrow((px + 0.13, py), (px + 0.13 + 0.55 * v, py), color=GREY, width=0.7)
    for (x, low), s in go.items():
        y0 = 4.15 if s < 0 else 2.85
        dot(c, x, y0, 0.13, "ink")
        c.arrow((x + 0.15, y0), (x + 0.15 + (0.8 if s < 0 else 0.32), y0), color="ink", width=1.3)
        c.arrow((x, y0 + 0.16 * s), (x, y0 + 1.35 * s), color="ink", width=1.0, dash="dashed")
    flux(c, (12.5, 4.0), (12.5, 1.7), "momentum", width=2.6)
    words(c, 12.4, 1.25, "momentum", colour=MOMENTUM)


@figure("t2-02-three-laws-first-card", size=(FULL, 2.9), kind="story",
        alt="A card with three columns. Molecules: the slope of the concentration, and D belongs to the material. Momentum: the slope of the "
            "speed, and eta belongs to the material. The third column is empty and waits for heat.")
def card(c):
    page(c, FULL, 2.9)
    rows = ((5.6, "what crosses"), (4.45, "what has a slope"), (3.3, "of the material"), (1.95, "the law"))
    for y, t in rows:
        words(c, 0.3, y, t, pos="right", colour="mutedtext")
    for k, (kind, col, cells) in enumerate((("molecules", "#15803D", ("molecules", "concentration $c$", "$D$", r"$J = -D\,\dfrac{\mathrm{d}c}{\mathrm{d}x}$")),
                                            ("momentum", MOMENTUM, ("momentum", "speed $u$", r"$\eta$", r"$\tau_\mathrm{s} = -\eta\,\dfrac{\mathrm{d}u}{\mathrm{d}x}$")),
                                            ("heat", GREY, ("heat", "?", "?", "?")))):
        x = 3.35 + 3.4 * k
        c.polygon([(x, 1.2), (x + 3.1, 1.2), (x + 3.1, 6.6), (x, 6.6)], fill=tint(col, 0.93), color=col, width=1.2 if k < 2 else 0.9,
                  dash="solid" if k < 2 else "dashed", layer=BACK)
        for (y, _), t in zip(rows, cells):
            words(c, x + 1.55, y, t, colour=col if k < 2 or t == "heat" else GREY)
        if k < 2:
            flux(c, (x + 0.75, 6.15), (x + 2.35, 6.15), kind, width=1.6)
        words(c, x + 1.55, 0.7, ("Chapter 1", "this chapter", "Chapter 3")[k], colour="mutedtext")


@figure("t2-02-shell-in-four-lines", size=(FULL, 2.9), kind="mechanism",
        alt="On the left a film on a wall with a thin upright slice in it. An arrow goes in at the left face, a black arrow for the weight "
            "points down inside, and a longer arrow goes out at the right face. On the right the four lines of the balance.")
def shell(c):
    page(c, FULL, 2.9)
    rect(c, 0.9, 1.5, 5.3, 6.3, colour=None, fill=AMBER, k=0.88, width=0, layer=BACK)
    c.segment((0.9, 1.5), (0.9, 6.3), color=AMBER, width=1.0)
    hatch(c, 5.3, 1.5, 5.7, 6.3)
    rect(c, 2.6, 1.5, 3.6, 6.3, colour=AMBER, fill=AMBER, k=0.62, width=1.0)
    flux(c, (1.6, 4.9), (2.55, 4.9), "momentum", width=1.6)
    flux(c, (3.65, 4.9), (5.15, 4.9), "momentum", width=2.8)
    c.arrow((3.1, 4.3), (3.1, 2.5), color="ink", width=1.8)
    words(c, 2.0, 5.35, "1", colour=MOMENTUM)
    words(c, 2.88, 3.5, "2")
    words(c, 4.4, 5.4, "3", colour=MOMENTUM)
    c.arrow((2.6, 1.3), (3.6, 1.3), color="ink", width=0.7, both=True)
    c.text((3.1, 0.9), r"$\Delta x$")
    words(c, 1.6, 0.9, "free face")
    words(c, 5.5, 0.9, "wall", colour=STILL)
    for y, n, t, f, col in ((5.9, "1", "in", r"$\tau_\mathrm{s}(x)$", MOMENTUM), (4.75, "2", "made inside", r"$\rho g\,\Delta x$", "ink"),
                            (3.6, "3", "out", r"$\tau_\mathrm{s}(x+\Delta x)$", MOMENTUM)):
        words(c, 6.6, y, f"{n}  {t}", pos="right", colour=col)
        words(c, 9.9, y, f, pos="right", colour=col)
    c.segment((6.6, 3.0), (13.1, 3.0), color=GREY, width=0.8)
    words(c, 6.6, 2.4, "4  steady", pos="right")
    words(c, 6.6, 1.6, r"$\tau_\mathrm{s}(x+\Delta x) - \tau_\mathrm{s}(x) = \rho g\,\Delta x$", pos="right")


@figure("t2-02-check-which-way", size=(FULL, 2.4), kind="graph",
        alt="Three gaps between plates. In A the upper plate is fast and the lower one stands. In B both plates and the liquid have the same "
            "speed. In C the lower plate is fast and the upper one stands.")
def which(c):
    page(c, FULL, 2.4)
    for k, (name, f) in enumerate((("A", lambda s: s), ("B", lambda s: 0.6), ("C", lambda s: 1 - s))):
        x = 0.6 + 4.35 * k
        gap(c, x, 1.7, 3.6, 2.6, f, scale=2.1, n=4, liquid=BLUE, start=0.2)
        words(c, x + 1.8, 0.75, name)
        for y, v in ((5.0, f(1)), (1.12, f(0))):
            if v and not (y < 2):
                c.arrow((x + 0.72, y), (x + 0.72 + 2.1 * v, y), color="ink", width=1.6)
            elif v:
                c.arrow((x + 0.72, 1.12), (x + 0.72 + 2.1 * v, 1.12), color="ink", width=1.6)
    says(c, 13.2, 5.75, "invented")
