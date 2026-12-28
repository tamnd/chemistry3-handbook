"""P9, Chapter 4: two dark rooms, doors, maps with a change of spin, and shares as streams."""

from _p9_aft import NIGHT, PALEGREEN, SEA, UNIT, glowing, mix, night
from _p9_jab import DONE, FILL, FULL, GLOW, GREY, HEAT, INK, LIGHT, SPIN, bold, card, figure, heat, light, math, page, power, state, tint, turn, words
from _streams import split

COLOURS = "real"
S0, S1, T1 = "S$_0$", "S$_1$", "T$_1$"
YELLOW, WOOD = "#FDE68A", "#C9A27A"


@figure("p9-04-opening-star-and-frozen-tube", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two dark rooms side by side. Left: a bedroom at night with a bed, a lamp that is off, and a pale green star that shines on the ceiling. Right: a laboratory with a lamp that is off and a glass tube in a holder, which shines blue-green.")
def opening(c):
    """P9, Chapter 4, fig:aft-opening."""
    page(c, FULL, 3.0)
    dim = mix(NIGHT, "#FFFFFF", 0.25)
    for x, s in ((0.1, "a bedroom"), (6.78, "a laboratory")):
        night(c, x, 0.85, x + 6.55, 7.5)
        words(c, x + 3.27, 0.4, s)
    # the star on the ceiling
    c.polygon([(0.1, 7.0), (6.65, 7.0), (6.65, 7.36), (0.1, 7.36)], fill=mix(NIGHT, "#FFFFFF", 0.12), color=None)
    u, v = 3.6, 6.0
    for r, k in ((1.0, 0.86), (0.78, 0.7), (0.56, 0.0)):
        pts = [(u + (r if n % 2 == 0 else 0.45 * r) * math.sin(math.pi * n / 5), v + (r if n % 2 == 0 else 0.45 * r) * math.cos(math.pi * n / 5)) for n in range(10)]
        c.polygon(pts, fill=mix(PALEGREEN, NIGHT, k), color=None)
    # a bed with a sleeper
    c.path([(0.75, 3.35), (0.75, 1.3)], color=dim, width=2.6)
    c.path([(5.0, 2.45), (5.0, 1.3)], color=dim, width=2.6)
    c.polygon([(0.8, 1.75), (4.95, 1.75), (4.95, 2.2), (0.8, 2.2)], fill=dim, color=None)
    c.path([(1.95, 2.2), (2.2, 2.65), (3.0, 2.85), (3.9, 2.75), (4.7, 2.5), (4.95, 2.2)], color=dim, fill=mix(NIGHT, "#FFFFFF", 0.4), closed=True)
    c.circle((1.45, 2.55), 0.3, fill=mix(NIGHT, "#FFFFFF", 0.55), color=None)
    # a lamp that is off
    c.segment((5.9, 1.3), (5.9, 2.6), color=dim, width=1.8)
    c.polygon([(5.5, 2.6), (6.3, 2.6), (6.1, 3.2), (5.7, 3.2)], fill=dim, color=None)
    words(c, 5.9, 3.55, "off", color="#CBD5E1")
    # the frozen tube in its holder
    x = 10.4
    c.segment((x - 1.5, 1.35), (x - 1.5, 6.4), color=dim, width=2.6)
    c.segment((x - 2.2, 1.35), (x + 1.2, 1.35), color=dim, width=3.4)
    c.segment((x - 1.5, 5.6), (x + 0.45, 5.6), color=dim, width=2.6)
    c.polygon([(x - 0.42, 5.1), (x - 0.42, 2.75), (x - 0.3, 2.4), (x, 2.25), (x + 0.3, 2.4), (x + 0.42, 2.75), (x + 0.42, 5.1)], fill=SEA, color=None)
    glowing(c, [(x - 0.42, 6.2), (x - 0.42, 2.75), (x - 0.3, 2.4), (x, 2.25), (x + 0.3, 2.4), (x + 0.42, 2.75), (x + 0.42, 6.2)], SEA)
    # the lamp of the laboratory, off
    c.polygon([(12.1, 3.9), (13.0, 3.65), (13.0, 4.75), (12.1, 4.5)], fill=dim, color=None)
    c.segment((12.75, 3.7), (12.75, 1.35), color=dim, width=1.8)
    words(c, 12.6, 5.1, "off", color="#CBD5E1")


@figure("p9-04-door-with-a-gap", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Three doors with light behind them. An open door: singlet to singlet, 10 to the 6 to 10 to the 9 per second. A shut door: the pure rule for a change of spin, zero. A door with a small gap: a real molecule, 10 to the minus 1 to 10 to the 2 per second.")
def door(c):
    """P9, Chapter 4, fig:aft-door."""
    page(c, FULL, 2.8)
    items = (("open", "singlet to singlet", 0.25, power(6) + " to " + power(9) + " " + UNIT), ("shut", "the spin turns, by the rule", 1.0, "0 " + UNIT), ("nearly shut", "the spin turns, in reality", 0.86, power(-1) + " to " + power(2) + " " + UNIT))
    for k, (head, what, leaf, rate) in enumerate(items):
        x = 0.1 + 4.45 * k
        card(c, x, 0.1, x + 4.3, 7.0)
        words(c, x + 2.15, 6.55, bold(head))
        a, b = x + 1.15, x + 3.15
        c.polygon([(a, 2.1), (b, 2.1), (b, 6.0), (a, 6.0)], fill=YELLOW, color=INK, width=2.0)
        e = a + leaf * (b - a)
        d = 0.0 if leaf == 1 else (0.42 if leaf < 0.5 else 0.16)
        c.polygon([(a, 2.1), (e, 2.1 - d), (e, 6.0 + d * 0.6), (a, 6.0)], fill=WOOD, color=INK, width=1.3)
        c.circle((e - (0.1 if leaf < 0.5 else 0.25), 4.0), 0.07, fill=INK, color=INK)
        words(c, x + 2.15, 1.25, what)
        words(c, x + 2.15, 0.6, rate, color=GLOW if k == 0 else SPIN)


@figure("p9-04-sideways-arrow", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="A map with S0 at the bottom, S1 at the left above and T1 at the right, lower than S1. T1 has a ladder of thin rungs above it up to the height of S1. A dashed arrow goes level from S1 to the highest rung, and short wavy arrows lead down the rungs to T1.")
def sideways(c):
    """P9, Chapter 4, fig:aft-sideways."""
    page(c, FULL, 3.0)
    s1, t1 = 6.2, 3.8
    state(c, 1.5, 5.0, 0.8, S0)
    state(c, 1.5, 5.0, s1, S1, GLOW)
    state(c, 7.2, 10.4, t1, T1, SPIN, rungs=tuple(0.48 * n for n in range(1, 6)), side="right")
    light(c, (2.3, 0.85), (2.3, s1 - 0.05), color=LIGHT)
    words(c, 2.5, 3.4, "a photon goes in", pos="right", color=LIGHT)
    turn(c, (5.1, s1), (7.15, s1))
    words(c, 6.1, 6.65, "change of spin", color=SPIN)
    for n in range(5):
        x = 7.75 + 0.5 * n
        heat(c, (x, s1 - 0.48 * n), (x, s1 - 0.48 * (n + 1)), turns=1.5, amp=0.07)
    words(c, 10.7, 5.9, "small steps down,", pos="right", color=HEAT)
    words(c, 10.7, 5.4, "heat for the", pos="right", color=HEAT)
    words(c, 10.7, 4.9, "neighbours", pos="right", color=HEAT)
    c.segment((5.15, s1 - 0.12), (5.15, t1), color=GREY, width=0.7, dash="dotted")
    c.segment((4.9, t1), (7.1, t1), color=GREY, width=0.7, dash="dotted")
    words(c, 5.3, 4.6, "the gap", pos="right", color=GREY)


@figure("p9-04-slow-but-still-first", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Four fields. In each a stream for 100 molecules in S1 parts into glow, blue, heat, grey, and T1, orange. With the rate constant 10 to the 6 nearly all is glow, 95, and T1 gets 0.5. With 10 to the 8 T1 gets 32. With 3 times 10 to the 8 it gets 59. With 10 to the 10 it gets 98.")
def slow(c):
    """P9, Chapter 4, fig:aft-slow-but-first. Glow 2e8, loss 1e7 per second."""
    page(c, FULL, 3.4)
    for n, (k, name) in enumerate(((1e6, power(6)), (1e8, power(8)), (3e8, "$3 \\times 10^{8}$"), (1e10, power(10)))):
        x, y = 0.1 + 6.68 * (n % 2), 4.45 - 4.33 * (n // 2)
        card(c, x, y, x + 6.55, y + 4.18)
        words(c, x + 3.27, y + 3.8, "change of spin " + name + " " + UNIT)
        whole = 2e8 + 1e7 + k
        shares = [2e8 / whole, 1e7 / whole, k / whole]
        assert abs(sum(shares) - 1) < 1e-12
        ends = (y + 2.7, y + 1.7, y + 0.75) if n < 3 else (y + 3.0, y + 2.45, y + 1.2)
        split(c, x + 0.95, y + 1.75, x + 1.7, x + 3.7, [(s, h, e) for s, h, e in zip(shares, (GLOW, HEAT, SPIN), ends, strict=True)], 1.3)
        words(c, x + 0.75, y + 1.75, S1, pos="left", color=GLOW)
        for s, h, e, w in zip(shares, (GLOW, HEAT, SPIN), ends, ("glow", "loss", T1), strict=True):
            v = 100 * s
            words(c, x + 4.35, e, f"{w} {v:.1f}" if v < 10 or v > 99.5 else f"{w} {v:.0f}", pos="right", color=h)


@figure("p9-04-check-forbidden", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A table with seven ways. 1: S0 to S1, light is taken up. 2: S0 to T1, light is taken up. 3: S1 to S0, light is given out. 4: S1 to S0, without light. 5: S1 to T1, without light. 6: T1 to S0, light is given out. 7: T1 to S0, without light.")
def seven(c):
    """P9, Chapter 4, fig:aft-check-forbidden."""
    page(c, FULL, 2.9)
    words(c, 1.2, 6.95, bold("way"))
    words(c, 3.0, 6.95, bold("from"))
    words(c, 5.3, 6.95, bold("to"))
    words(c, 7.2, 6.95, bold("what happens"), pos="right")
    for n, (a, b, s) in enumerate(((S0, S1, "takes up light"), (S0, T1, "takes up light"), (S1, S0, "gives out light"), (S1, S0, "without light"), (S1, T1, "without light"), (T1, S0, "gives out light"), (T1, S0, "without light"))):
        y = 6.05 - 0.9 * n
        c.segment((0.3, y + 0.45), (13.1, y + 0.45), color=GREY, width=0.5)
        words(c, 1.2, y, bold(str(n + 1)))
        words(c, 3.0, y, a)
        c.arrow((3.7, y), (4.6, y), color=GREY, width=1.1)
        words(c, 5.3, y, b)
        words(c, 7.2, y, s, pos="right")


@figure("p9-04-error-slow-fluorescence", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Three maps, each with S0, S1 and T1. A, glow: a straight arrow from S1 to S0. B, afterglow: a dashed arrow from S1 to T1 and a shorter straight arrow from T1 to S0. C, late glow: a dashed arrow from T1 back up to S1 and a straight arrow from S1 to S0, as long as in A.")
def three(c):
    """P9, Chapter 4, fig:aft-slow-error."""
    page(c, FULL, 2.9)
    s0, t1, s1 = 1.75, 4.45, 5.5
    for k, (head, foot) in enumerate((("A  glow", "at once"), ("B  afterglow", "late, redder"), ("C  late glow", "late, colour of A"))):
        x = 0.1 + 4.45 * k
        card(c, x, 0.1, x + 4.3, 7.25)
        words(c, x + 2.15, 6.8, bold(head))
        state(c, x + 0.75, x + 3.9, s0, S0)
        state(c, x + 0.75, x + 1.95, s1, S1, GLOW)
        state(c, x + 2.6, x + 3.6, t1, T1, SPIN, side="right")
        if k != 1:
            light(c, (x + 1.1, s1), (x + 1.1, s0 + 0.05), color=GLOW)
        else:
            light(c, (x + 3.1, t1), (x + 3.1, s0 + 0.05), color=SPIN)
        if k == 1:
            turn(c, (x + 2.0, s1 - 0.05), (x + 2.95, t1 + 0.12))
        if k == 2:
            turn(c, (x + 2.95, t1 + 0.08), (x + 2.0, s1 - 0.12))
        words(c, x + 2.15, 0.75, foot, color=SPIN if k == 1 else GLOW)


@figure("p9-04-check-yield-of-late-light", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A stream of 100 molecules in S1 parts into 40 that take other ways and 60 that go to T1. The stream of T1 parts into one part with light and three parts without light. The number of photons is not given.")
def late(c):
    """P9, Chapter 4, fig:aft-check-yield."""
    page(c, FULL, 2.6)
    scale = 0.026
    split(c, 1.1, 3.9, 2.6, 5.4, [(40, GREY, 5.6), (60, SPIN, 2.45)], scale, color=GLOW)
    words(c, 0.95, 3.9, S1, pos="left", color=GLOW)
    words(c, 1.85, 3.9, "100", color=GLOW)
    words(c, 6.0, 5.6, "40 take other ways", pos="right", color=GREY)
    split(c, 5.82, 2.45, 7.6, 10.1, [(15, SPIN, 4.0), (45, HEAT, 1.5)], scale, color=SPIN)
    words(c, 6.75, 2.45, "60 in T$_1$", color=SPIN)
    words(c, 10.7, 4.0, "light: 1 part of 4", pos="right", color=SPIN)
    words(c, 10.85, 1.5, "heat: 3 parts", pos="right", color=HEAT)


@figure("p9-04-where-94-kilojoules-go", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A stream of 180 kilojoules per mole from the triplet parts in two. 94.3 go into the electrons of oxygen, 85.7 become heat at once. The stream of 94.3 goes on and parts later into heat, in most cases, and a reaction.")
def account(c):
    """P9, Chapter 4, fig:aft-where-94."""
    assert round(180 - 94.3, 1) == 85.7
    page(c, FULL, 2.9)
    scale = 1.9 / 180
    split(c, 2.3, 3.9, 3.6, 6.2, [(94.3, GLOW, 5.0), (85.7, HEAT, 2.1)], scale, color=SPIN)
    words(c, 1.0, 4.4, "the triplet", color=SPIN)
    words(c, 1.0, 3.9, "pays 180", color=SPIN)
    words(c, 1.0, 3.4, "kJ/mol", color=SPIN)
    words(c, 6.8, 2.1, "85.7 heat, at once", pos="right", color=HEAT)
    w = 94.3 * scale
    c.polygon([(6.62, 5.0 - w / 2), (9.0, 5.0 - w / 2), (9.0, 5.0 + w / 2), (6.62, 5.0 + w / 2)], fill=tint(GLOW, 0.75), color=None, layer=FILL)
    words(c, 7.85, 5.0, "94.3 in ${}^{1}\\mathrm{O_2}$", color=GLOW)
    split(c, 9.0, 5.0, 9.2, 10.9, [(78, HEAT, 5.15), (16.3, DONE, 3.6)], scale, color=GLOW)
    words(c, 11.45, 5.4, "later heat,", pos="right", color=HEAT)
    words(c, 11.45, 4.9, "in most cases", pos="right", color=HEAT)
    words(c, 11.45, 3.6, "or a reaction", pos="right", color=DONE)
    words(c, 13.3, 0.45, "the last fork is a sketch, not to scale", pos="left", color=GREY)


@figure("p9-04-problem-map-with-mistakes", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="A map with S0 at the bottom, S1 at the left and T1 at the right, which stands higher than S1. A straight arrow goes up from S0 to S1 and is called light. A wavy arrow goes down from S1 to S0 and is called glow. A straight thick arrow goes from S1 to T1 and is called change of spin. A straight arrow goes down from T1 to S0 and is called late light.")
def wrong(c):
    """P9, Chapter 4, fig:aft-problem-wrong. The three mistakes are on purpose: T1 above S1, a wavy arrow for the glow, a straight one for the change of spin."""
    page(c, FULL, 2.6)
    s0, s1, t1 = 0.8, 4.5, 5.6
    c.segment((1.2, s0), (11.6, s0), color=INK, width=2.4)
    words(c, 1.05, s0, S0, pos="left")
    state(c, 1.2, 5.6, s1, S1)
    state(c, 7.6, 11.0, t1, T1, side="right")
    light(c, (2.0, s0 + 0.05), (2.0, s1 - 0.05), color=INK)
    words(c, 2.2, 2.7, "light", pos="right")
    heat(c, (4.4, s1 - 0.05), (4.4, s0 + 0.05), color=INK, turns=7)
    words(c, 4.7, 2.7, "glow", pos="right")
    light(c, (5.7, s1 + 0.05), (7.5, t1 - 0.05), color=INK)
    words(c, 6.3, 5.85, "change of spin")
    light(c, (9.3, t1 - 0.05), (9.3, s0 + 0.05), color=INK)
    words(c, 9.5, 2.7, "late light", pos="right")
