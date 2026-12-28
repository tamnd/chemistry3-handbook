"""P9, Chapter 10: the chair and what protects it. Drawings of a story and of ideas; where chains are cut, the count is asserted."""

import random

from _p9_10 import (
    BACK,
    FILL,
    FULL,
    GREY,
    HEAT,
    INK,
    LIGHT,
    MARK,
    REACT,
    REF,
    UNKNOWN,
    WRONG,
    W,
    atom,
    bold,
    bond,
    card,
    chain,
    chair,
    cross,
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

PLASTIC, YELLOW = "#EEF2F7", "#F3EBD6"


@figure("p9-10-opening-a-brittle-chair", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="Two pictures of one garden chair. First summer: the chair is smooth and white, and the sun shines on it. Tenth summer: the seat is broken in the middle, chalk lies on the grass below and cracks run over the back.")
def opening(c):
    """fig:ktn-opening."""
    page(c, 2.5)
    for x, t in ((0.2, "the first summer"), (6.85, "the tenth summer")):
        c.polygon([(x, 0.75), (x + 6.35, 0.75), (x + 6.35, 6.2), (x, 6.2)], fill="#EFF6FF", color=None, layer=BACK)
        c.polygon([(x, 0.75), (x + 6.35, 0.75), (x + 6.35, 1.7), (x, 1.7)], fill="#D9EBD3", color=None, layer=BACK)
        words(c, x + 3.17, 0.35, t)
        sun(c, x + 5.3, 5.3, 0.38)
        for k in range(3):
            ray(c, (x + 4.75 - 0.35 * k, 5.05 + 0.2 * k), (x + 4.1 - 0.35 * k, 4.45 + 0.2 * k))
    chair(c, 1.7, 1.35, 1.85)
    chair(c, 8.35, 1.35, 1.85, broken=True, color=YELLOW)
    rnd = random.Random(3)
    for _ in range(26):
        c.circle((rnd.uniform(8.8, 10.4), rnd.uniform(1.15, 1.55)), 0.045, fill="white", color=GREY, width=0.5, layer=MARK)
    for h in (0.25, 0.5, 0.72):
        y = 1.35 + 1.85 * (1.0 + h)
        c.path([(8.62 - 0.08 * h, y), (8.72, y + 0.09), (8.8, y - 0.03), (8.9 - 0.15 * h, y + 0.05)], color=INK, width=0.8)
    lines(c, 11.6, 3.2, ["chalk", "and cracks"])


@figure("p9-10-where-plastic-takes-light", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A tangle of long chains in a block of plastic. Four arrows of light come from the left. Two go through, one is thrown back, and one ends at a C=O group in a chain. From there two arrows lead to the words road one and road two.")
def guest(c):
    """fig:ktn-guest."""
    page(c, 2.6)
    c.polygon([(3.0, 0.35), (9.3, 0.35), (9.3, 6.3), (3.0, 6.3)], fill=PLASTIC, color=GREY, width=1.0, layer=BACK)
    t = np.linspace(0, 1, 160)
    for k in range(6):
        y = 0.95 + 0.95 * k
        chain(c, [(3.05 + 6.2 * u, y + 0.3 * math.sin(math.tau * (2.2 * u + 0.31 * k)) + 0.16 * math.sin(math.tau * (5.1 * u + 0.17 * k * k))) for u in t], color=tint(GREY, 0.35), width=1.3)
    for y in (5.75, 1.3):
        ray(c, (0.4, y), (10.6, y - 0.35), color=LIGHT)
    ray(c, (0.4, 4.9), (3.0, 4.45))
    ray(c, (3.0, 4.45), (0.6, 4.05))
    ray(c, (0.4, 2.65), (5.85, 3.1))
    c.circle((6.45, 3.25), 0.72, fill="white", color=REACT, width=1.3, layer=FILL)
    atom(c, 6.4, 3.0, "C")
    atom(c, 6.4, 3.65, "O")
    bond(c, (6.4, 3.0), (6.4, 3.65), 2, (0.17, 0.17))
    chain(c, [(5.86, 2.78), (6.22, 2.92)], color=INK, width=1.1)
    chain(c, [(6.58, 2.92), (6.98, 2.77)], color=INK, width=1.1)
    step(c, (7.2, 3.45), (9.75, 4.3), color=REACT)
    step(c, (7.2, 3.05), (9.75, 2.5), color=REACT)
    lines(c, 9.9, 4.45, ["road one: a cut and", "two radicals"], pos="right", color=REACT)
    lines(c, 9.9, 2.65, ["road two: a cut and", "two whole pieces"], pos="right", color=REACT)
    words(c, 10.75, 5.4, "goes through", "right", color=LIGHT)
    words(c, 10.75, 0.95, "goes through", "right", color=LIGHT)
    words(c, 0.4, 3.6, "thrown back", "right", color=LIGHT)
    words(c, 0.4, 2.15, "taken", "right", color=LIGHT)


@figure("p9-10-round-with-oxygen", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A wheel with three stations. A chain radical P takes O2 and becomes the peroxide radical POO, which takes a hydrogen atom from a chain PH and leaves POOH and a new P radical. Light enters at a C=O group and at POOH, which breaks into PO and OH radicals.")
def with_oxygen(c):
    """fig:ktn-round."""
    page(c, 2.8)
    x, y, r = 6.3, 3.75, 1.75
    for a, t in ((180, "P"), (0, "POO")):
        px = x + r * math.cos(math.radians(a))
        atom(c, px, y, t, INK)
        dot(c, px + 0.17 + 0.13 * len(t), y + 0.03)
    round_way(c, x, y, r, 165, 17, REACT)
    round_way(c, x, y, r, -14, -164, REACT)
    step(c, (6.3, 6.7), (6.3, 5.65), color=REACT)
    words(c, 6.5, 6.55, "O₂ goes in", "right")
    words(c, 6.3, y, bold("in the dark too"))
    words(c, 5.1, 1.15, "a chain PH goes in", "left")
    step(c, (5.2, 1.2), (5.75, 1.85), color=REACT)
    step(c, (6.95, 1.95), (7.75, 1.35), color=REACT)
    atom(c, 8.35, 1.15, "POOH", INK)
    # light at the guest and at the peroxide
    ray(c, (0.3, 5.7), (1.05, 4.6))
    lines(c, 1.4, 4.1, ["a C=O group", "in a chain"])
    step(c, (2.55, 3.75), (4.0, 3.75))
    ray(c, (8.9, 2.85), (8.45, 1.55))
    step(c, (9.0, 1.15), (10.0, 1.15))
    atom(c, 10.65, 1.15, "PO", INK)
    dot(c, 10.99, 1.18)
    words(c, 11.35, 1.15, "+")
    atom(c, 11.95, 1.15, "HO", INK)
    dot(c, 12.29, 1.18)
    words(c, 0.3, 6.25, bold("light, first place"), "right", color=LIGHT)
    words(c, 9.1, 2.95, bold("light, second place"), "right", color=LIGHT)
    lines(c, 11.4, 0.6, ["two new radicals"], color=REACT)
    lines(c, 9.35, 5.1, ["each turn: one O₂ in,", "one peroxide group left"], pos="right", color=GREY)


@figure("p9-10-one-cut-half-the-length", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Left, four long chains of the same length. Right, the same four chains, each with one cut at a random place, so that there are eight pieces.")
def half(c):
    """fig:ktn-half. The mean of the eight pieces is one half of a chain, wherever the cuts are."""
    page(c, 2.0)
    n, rnd, pieces = 40, random.Random(11), []

    def zig(x, y, i, j, color):
        c.path([(x + 0.142 * k, y + (0.1 if k % 2 else -0.1)) for k in range(i, j)], color=color, width=1.5)
    for k in range(4):
        y = 4.0 - 0.85 * k
        cut = rnd.randint(6, n - 6)
        zig(0.3, y, 0, n, INK)
        zig(7.3, y, 0, cut, UNKNOWN)
        zig(7.3, y, cut, n, REF)
        cross(c, 7.3 + 0.142 * (cut - 0.5), y, 0.12, WRONG)
        pieces += [cut, n - cut]
    assert np.mean(pieces) == n / 2 and len(pieces) == 8
    step(c, (6.1, 2.75), (6.95, 2.75))
    words(c, 3.1, 0.6, "4 chains")
    words(c, 10.1, 0.6, "8 pieces, on average half as long")
    words(c, 3.1, 4.75, "new")
    words(c, 10.1, 4.75, "one cut for each chain")


@figure("p9-10-chalk-and-cracks", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three cuts through a wall of plastic with white grains in it. New: a smooth surface with the grains inside. Later: small cracks in a thin skin. Much later: a deep crack, and loose grains lie on the surface.")
def chalk(c):
    """fig:ktn-chalk."""
    page(c, 2.6)
    for k, name in enumerate(("new", "after some summers", "after many summers")):
        x = 0.25 + 4.4 * k
        top = 4.6
        rnd = random.Random(21)
        grains = [(x + 0.25 + 0.62 * i + rnd.uniform(-0.1, 0.1), 4.33 - 0.55 * j + rnd.uniform(-0.1, 0.1)) for j in range(6) for i in range(6)]
        c.polygon([(x, 1.1), (x + 3.9, 1.1), (x + 3.9, top), (x, top)], fill="#D3DCE8", color=None, layer=BACK)
        skin = {0: 0, 1: 0.5, 2: 0.85}[k]
        if skin:
            c.polygon([(x, top - skin), (x + 3.9, top - skin), (x + 3.9, top), (x, top)], fill="#E9D8A6", color=None, layer=BACK)
        for i, a in enumerate({0: (), 1: (0.56, 1.8, 3.04), 2: (0.56, 1.18, 2.42, 3.66)}[k]):
            deep = 0.45 if k == 1 else (2.4 if i == 2 else 0.85)
            wide = 0.06 if k == 1 else 0.14
            c.polygon([(x + a - wide, top + 0.02), (x + a + wide, top + 0.02), (x + a + 0.04, top - 0.55 * deep), (x + a, top - deep), (x + a - 0.05, top - 0.5 * deep)], fill="white", color=GREY, width=0.7, layer=FILL)
        free = 0
        for i, (gx, gy) in enumerate(grains):
            if k == 2 and i < 6:
                gy, free = top + 0.1 + 0.12 * (i % 2), free + 1
            c.circle((gx, gy), 0.1, fill="white", color=INK, width=0.7, layer=MARK)
        assert free == (6 if k == 2 else 0)
        if k == 0:
            c.segment((x, top), (x + 3.9, top), color=INK, width=1.4)
        for a in (0.9, 1.95, 3.0):
            ray(c, (x + a - 0.3, 6.1), (x + a, 5.05))
        words(c, x + 1.95, 0.6, name)


@figure("p9-10-three-protectors", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A way from left to right with three gates. Light, gate 1 with soot and absorbers, an excited molecule, gate 2 with quenchers, a radical, gate 3 with phenols and hindered amines, a cut in the chain. The arrow becomes thinner at each gate.")
def protectors(c):
    """fig:ktn-protectors."""
    page(c, 2.3)
    y, wide = 3.55, (1.0, 0.55, 0.28, 0.1)
    gates = (3.35, 6.75, 10.15)
    xs = (0.3, *gates, 13.1)
    for k, h in enumerate(wide):
        c.polygon([(xs[k], y - h / 2), (xs[k + 1], y - h / 2), (xs[k + 1], y + h / 2), (xs[k], y + h / 2)], fill=tint([LIGHT, LIGHT, REACT, REACT][k], 0.6), color=None, layer=BACK)
    for x, name, who in zip(gates, ("gate 1", "gate 2", "gate 3"), (["soot, absorbers,", "some pigments"], ["quenchers"], ["phenols,", "hindered amines"]), strict=True):
        for s in (-1, 1):
            c.polygon([(x - 0.12, y + s * 0.62), (x + 0.12, y + s * 0.62), (x + 0.12, y + s * 1.25), (x - 0.12, y + s * 1.25)], fill=REF, color=INK, width=0.8)
        words(c, x, y + 1.6, bold(name))
        lines(c, x, 1.75, who, color=REF)
    for x, t, color in ((1.7, "the photon", LIGHT), (5.05, "an excited molecule", LIGHT), (8.45, "a radical", REACT), (11.9, "a cut", WRONG)):
        words(c, x, y + 0.75, t, color=color)
    words(c, 6.7, 0.55, "The band shows the order and not the numbers: a sketch.", color=GREY)


@figure("p9-10-titanium-dioxide-has-two-faces", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three grains of titanium dioxide in light. The first takes ultraviolet light and there is shade behind it. The second is bare: the energy goes to the surface, and water and oxygen become radicals. The third has a coat, and the energy becomes heat inside.")
def faces(c):
    """fig:ktn-two-faces."""
    page(c, 2.7)
    for k, (name, text) in enumerate((("it stops the light", ["what lies behind it", "is safe"]), ("bare: it makes radicals", ["they attack the plastic", "around the grain"]), ("with a coat", ["the energy stays inside", "and becomes heat"]))):
        x = 2.25 + 4.45 * k
        card(c, x - 2.1, 0.2, x + 2.1, 6.65, GREY, 0.97)
        words(c, x, 6.25, bold(name))
        if k == 2:
            c.circle((x, 3.7), 1.0, fill=tint(UNKNOWN, 0.5), color=UNKNOWN, width=1.0, layer=FILL)
        c.circle((x, 3.7), 0.8, fill="white", color=INK, width=1.2, layer=FILL)
        words(c, x, 3.7, "TiO₂")
        ray(c, (x - 1.75, 5.6), (x - 0.85, 4.5))
        lines(c, x, 1.25, text)
    x = 2.25
    ray(c, (x - 0.75, 5.75), (x - 0.35, 4.75))
    c.polygon([(x + 0.32, 2.97), (x + 0.79, 3.6), (x + 1.75, 2.45), (x + 1.25, 1.75)], fill="#C9CED6", color=None, layer=FILL)
    words(c, x + 1.0, 2.55, "shade")
    x = 6.7
    step(c, (x + 0.62, 4.25), (x + 1.05, 4.75), color=REACT)
    step(c, (x + 0.65, 3.2), (x + 1.05, 2.75), color=REACT)
    atom(c, x + 1.35, 5.05, "O_2", REACT)
    dot(c, x + 1.67, 5.08)
    words(c, x + 1.6, 5.4, "−", color=REACT)
    atom(c, x + 1.35, 2.5, "HO", REACT)
    dot(c, x + 1.69, 2.53)
    x = 11.15
    heat(c, (x + 0.85, 4.35), (x + 1.65, 5.2), HEAT, 4, 0.08)
    words(c, x + 1.15, 2.55, "coat", color=UNKNOWN)


@figure("p9-10-summary-ticket-road-cage", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Six stations in a line: the photon is taken, the bond opens, the pair leaves the cage, oxygen and the wheel, the chain is cut, the chair cracks. Under the first five stations an arrow leads down to the way that most take.")
def summary(c):
    """fig:ktn-summary."""
    page(c, 2.9)
    stations = ((["a photon", "is taken"], LIGHT, ["goes through or", "is thrown back"]), (["a bond", "opens"], LIGHT, ["calms down,", "stays whole"]), (["the pair", "gets away"], REACT, ["closes again", "in the cage"]),
                (["oxygen and", "the wheel"], REACT, ["a catcher", "ends it"]), (["the chain", "is cut"], WRONG, ["still tangled:", "the chair holds"]), (["the skin", "cracks"], WRONG, None))
    n = 0
    for k, (name, color, off) in enumerate(stations):
        x = 1.15 + 2.22 * k
        card(c, x - 0.93, 4.5, x + 0.93, 6.0, color, 0.88)
        lines(c, x, 5.47, name)
        words(c, x, 6.45, bold(str(k + 1)), color=color)
        if k < 5:
            step(c, (x + 0.95, 5.25), (x + 1.27, 5.25), color=color)
        if off:
            heat(c, (x, 4.4), (x, 3.0), GREY, 4, 0.08)
            lines(c, x, 2.55, off, color=GREY)
            n += 1
    assert n == 5
    for a, b, t in ((0.2, 4.35, "the law can say no here"), (4.65, 8.75, "the solid and the helpers"), (9.1, 13.2, "few cuts are enough")):
        c.segment((a, 1.45), (b, 1.45), color=INK, width=1.0)
        words(c, (a + b) / 2, 1.05, t)
    words(c, 0.2, 0.4, "Upper row: the way to a broken chair. Wavy arrows: where a traveller gets off.", "right", color=GREY)


@figure("p9-10-error-heat-did-it", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four panels, each with a chair and a chain. Cool and dark: no cross on the chain. Warm and dark: no cross. Cool and bright: three crosses. Warm and bright: seven crosses.")
def four(c):
    """fig:ktn-error-heat."""
    page(c, 2.6)
    for k, (warm, bright, cuts, place) in enumerate(((0, 0, 0, "a cellar"), (1, 0, 0, "a warm attic"), (0, 1, 3, "a cool garden"), (1, 1, 7, "a hot garden"))):
        x = 0.2 + 3.33 * k
        c.polygon([(x, 1.05), (x + 3.1, 1.05), (x + 3.1, 6.35), (x, 6.35)], fill="#FFFBEB" if bright else "#C9CED6", color=GREY, width=1.0, layer=BACK)
        chair(c, x + 0.95, 2.45, 1.05)
        if bright:
            sun(c, x + 0.6, 5.7, 0.26)
        words(c, x + 1.95, 5.75, "warm" if warm else "cool", color=HEAT if warm else UNKNOWN)
        words(c, x + 1.95, 5.25, "bright" if bright else "dark")
        c.path([(x + 0.25 + 0.13 * i, 1.65 + (0.09 if i % 2 else -0.09)) for i in range(21)], color=INK, width=1.3)
        for i in range(cuts):
            cross(c, x + 0.25 + 2.6 * (i + 0.6) / cuts, 1.65, 0.12, WRONG)
        words(c, x + 1.55, 0.6, place)
    assert W > 13


@figure("p9-10-lab-three-strips", size=(FULL, 2.7), aspect="auto", kind="apparatus",
        alt="Three set-ups. Strip W is taped to a window, and thick paper covers its lower half. Strip R lies in a cardboard box with a loose paper lid. Strip D is in a paper bag in a drawer.")
def strips(c):
    """fig:ktn-lab-strips."""
    page(c, 2.7)
    paper, thick = "#F5F3EC", "#C8AD7F"
    c.polygon([(0.4, 0.75), (4.6, 0.75), (4.6, 6.4), (0.4, 6.4)], fill="#E3F1FA", color=REF, width=3, layer=BACK)
    c.segment((2.5, 0.75), (2.5, 6.4), color=REF, width=2)
    sun(c, 1.3, 5.5, 0.3)
    c.polygon([(3.2, 1.7), (4.0, 1.7), (4.0, 5.7), (3.2, 5.7)], fill=paper, color=INK, width=0.9)
    c.polygon([(3.05, 1.55), (4.15, 1.55), (4.15, 3.7), (3.05, 3.7)], fill=thick, color=INK, width=0.9)
    c.polygon([(3.05, 5.55), (4.15, 5.55), (4.15, 5.85), (3.05, 5.85)], fill="#DDE7EE", color=GREY, width=0.6, layer=FILL)
    words(c, 3.6, 4.6, bold("W"))
    words(c, 1.45, 2.6, "cover")
    step(c, (1.95, 2.6), (2.95, 2.6), width=1.0)
    words(c, 1.45, 4.3, "light")
    step(c, (1.9, 4.3), (3.1, 4.6), color=LIGHT, width=1.0)
    c.polygon([(5.6, 1.6), (8.6, 1.6), (8.6, 3.1), (5.6, 3.1)], fill=thick, color=INK, width=1.0)
    c.polygon([(5.75, 1.75), (8.45, 1.75), (8.45, 2.95), (5.75, 2.95)], fill="#EADBC0", color=None)
    c.polygon([(5.95, 1.95), (8.25, 1.95), (8.25, 2.55), (5.95, 2.55)], fill=paper, color=INK, width=0.9)
    words(c, 7.1, 2.25, bold("R"))
    c.polygon([(5.3, 3.35), (8.75, 3.6), (8.75, 3.72), (5.3, 3.47)], fill=thick, color=INK, width=0.8)
    lines(c, 7.05, 4.65, ["a lid that lies loose:", "air gets in, light does not"])
    c.polygon([(9.7, 1.4), (13.1, 1.4), (13.1, 4.0), (9.7, 4.0)], fill="#E6D5B8", color=REF, width=2)
    c.polygon([(10.0, 1.7), (12.8, 1.7), (12.8, 3.7), (10.0, 3.7)], fill="#F6EFE2", color=INK, width=0.8)
    c.polygon([(10.25, 2.0), (12.5, 2.0), (12.5, 3.4), (10.25, 3.4)], fill="#D9BE92", color=INK, width=0.9)
    c.polygon([(10.45, 2.35), (11.9, 2.35), (11.9, 2.95), (10.45, 2.95)], fill=paper, color=GREY, width=0.8, dash="dashed")
    words(c, 11.17, 2.65, bold("D"))
    words(c, 11.4, 4.65, "a paper bag in a drawer")
    words(c, 2.5, 0.3, "inside of a window")
    words(c, 7.05, 0.3, "the same room, no sun")
    words(c, 11.4, 0.3, "dark")
