"""E3, Chapter 3: the molecules of a fat. One triglyceride, a straight and a bent chain, and the places on the glycerol part."""

from _e3_03 import BACKBONE, BENT, FULL, GREY, INK, STRAIGHT, SUGAR, TRANS, carbon, card, figure, group, head, np, page, tie, tint, words, zig


@figure("e3-03-one-triglyceride", size=(FULL, 2.05), kind="structure",
        alt="A fat molecule. In the middle stands a piece of three carbon atoms, the part from glycerol. Two straight chains of 18 carbon atoms go to the right, both stearic acid. "
            "A chain of 18 carbon atoms with one cis double bond in its middle goes to the left and has a bend there. It is oleic acid. Each chain is tied on through an oxygen atom, with a second oxygen atom on its first carbon atom.")
def one(c):
    page(c, FULL, 2.05)
    b, x = 0.36, 6.55
    g = [np.array([x - 0.18, 2.85]), np.array([x + 0.13, 2.35]), np.array([x - 0.18, 1.85])]
    c.polygon([(x - 0.62, 1.42), (x + 0.42, 1.42), (x + 0.42, 3.28), (x - 0.62, 3.28)], fill=tint(SUGAR, 0.88), color=None)
    c.path([tuple(p) for p in g], color=BACKBONE, width=2.0)
    for k, first in ((0, 1), (2, -1)):                                      # the outer chains, to the right
        s = 1 if k == 0 else -1
        o = g[k] + (0.55, 0.42 * s)
        group(c, o, "O")
        tie(c, g[k], o, INK, 1.4)
        c1 = o + (0.42, -0.24 * s)
        tie(c, c1, o, INK, 1.4)
        top = c1 + (0, -0.42 * s)
        group(c, top, "O")
        for d in (-0.035, 0.035):
            tie(c, c1 + (d, 0), top + (d, 0), INK, 1.1)
        carbon(c, zig(c1, 17, 0, b, first), STRAIGHT, 1.8)
    o = g[1] + (-0.72, 0.0)
    c.segment(g[1], o + (0.17, 0), color=INK, width=1.4)
    group(c, o, "O")
    c1 = o + (-0.36, -0.22)
    tie(c, c1, o, INK, 1.4)
    top = c1 + (0, -0.42)
    group(c, top, "O")
    for d in (-0.035, 0.035):
        tie(c, c1 + (d, 0), top + (d, 0), INK, 1.1)
    p = zig(c1, 17, 180, b, -1, (9,))
    carbon(c, p, BENT, 1.8, (9,), side=1, mark=BENT)
    words(c, x - 0.1, 3.75, "from glycerol", color=BACKBONE)
    words(c, 10.6, 4.0, "stearic acid", color=STRAIGHT)
    words(c, 10.6, 0.65, "stearic acid", color=STRAIGHT)
    words(c, 3.1, 4.0, "oleic acid", color=BENT)
    words(c, p[9][0] + 0.75, p[9][1] - 0.45, "cis", color=BENT)


@figure("e3-03-straight-and-bent", size=(FULL, 2.65), kind="structure",
        alt="Three acids with 18 carbon atoms. Stearic acid has no double bond and is a straight zigzag, melting point 69 degrees Celsius. "
            "Elaidic acid has a trans double bond in the middle and is as good as straight, 45 degrees. Oleic acid has a cis double bond at the same place and a bend, 13 to 14 degrees.")
def bent(c):
    page(c, FULL, 2.65)
    for y, name, ink, double, cis, what, t in ((5.75, "stearic acid", STRAIGHT, (), (), "no double bond", "69 °C"), (4.5, "elaidic acid", TRANS, (9,), (), "one, trans", "45 °C"),
                                               (2.95, "oleic acid", BENT, (9,), (9,), "one, cis", "13 to 14 °C")):
        c1 = np.array([3.75, y])
        up = -1 if cis else 1                                               # the bend goes down, where there is room
        p = zig(c1, 17, 0, 0.42, up, cis)
        carbon(c, p, ink, 2.0, double, side=1, mark=ink)
        for q, letters, side in ((c1 + (-0.36, 0.21 * up), "HO", "left"), (c1 + (0, -0.46 * up), "O", "right")):
            group(c, q, "OH" if side == "left" else letters, side)
            tie(c, c1, q, INK, 1.3)
        tie(c, c1 + (0.07, 0), c1 + (0.07, -0.46 * up), INK, 1.1)
        words(c, 0.1, y + 0.2, name, "right", ink)
        words(c, 0.1, y - 0.3, what, "right", GREY)
        words(c, 13.35, y + 0.1, t, "left", INK)
    head(c, 12.75, 6.4, "melts at")


@figure("e3-03-count-the-places", size=(FULL, 2.0), kind="drawing",
        alt="Six small combs with three teeth each, for two acids S and O. SSS, SSO, SOS, OSO, OOS and OOO. The second place is the middle one.")
def places(c):
    page(c, FULL, 2.0)
    for j, code in enumerate(("SSS", "SSO", "SOS", "OSO", "SOO", "OOO")):
        x = 0.25 + 2.2 * j
        card(c, x - 0.12, 0.95, x + 1.85, 4.85)
        c.segment((x + 0.25, 1.7), (x + 0.25, 4.1), color=BACKBONE, width=2.6)
        for k, a in enumerate(code):
            y = 4.1 - 1.2 * k
            ink = STRAIGHT if a == "S" else BENT
            if a == "S":
                c.segment((x + 0.25, y), (x + 1.25, y), color=ink, width=3.2)
            else:
                c.path([(x + 0.25, y), (x + 0.75, y), (x + 1.2, y - 0.36)], color=ink, width=3.2)
            words(c, x + 1.52, y - (0.0 if a == "S" else 0.4), a, color=ink)
        words(c, x + 0.87, 0.5, code)
