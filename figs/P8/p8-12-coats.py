"""P8, Chapter 12: the opening, the three views, and the coats of chains (sections 12.1 and 12.2)."""

import itertools

from _p8_12 import (BACK, BLUE, COAT, EDGE, FILL, FULL, GRAIN, GREY, HEAD, KT, MAIN, MARK, MUD, ORANGE, RED, SOOT, WATER, Paper, arrow, coat_push, coil, debye, figure, film, foam,
                    grain, hairs, math, page, polar, pull, push, random, says, scatter, smooth, sodium, soot, strand, tint, tumbler, vessel, words)

AH = 9.0e-21                                 # J, a value for latex, as in the text


def scribe(c, x, y):
    """A person who sits on the floor and writes on a sheet on the knees."""
    skin, cloth = "#9A6A45", "#F3EBDD"
    c.path(smooth([(x - 1.55, y + 0.05), (x - 1.5, y + 0.55), (x - 0.7, y + 1.0), (x + 0.5, y + 0.95), (x + 1.75, y + 0.6), (x + 1.8, y + 0.1)], 8) + [(x + 1.8, y), (x - 1.55, y)], closed=True,
           color="#7C6F5B", width=1.0, fill=cloth, layer=FILL)
    c.path(smooth([(x - 0.75, y + 0.8), (x - 0.85, y + 1.7), (x - 0.7, y + 2.5), (x - 0.15, y + 2.72), (x + 0.35, y + 2.45), (x + 0.3, y + 1.6), (x + 0.35, y + 0.85)], 8), closed=True, color="ink",
           width=0.9, fill=tint(skin, 0.25), layer=MAIN)
    c.circle((x - 0.05, y + 3.2), 0.42, color="ink", width=0.9, fill=tint(skin, 0.25), layer=MAIN)
    hair = [polar((x - 0.05, y + 3.2), a, 0.47) for a in range(55, 246, 12)]
    c.path([*hair, (x - 0.62, y + 2.62), (x - 0.18, y + 2.66), (x - 0.12, y + 3.15), (x + 0.12, y + 3.42)], closed=True, color="ink", width=0.8, fill="#2B2B33", layer=MARK)
    c.path([(x - 0.5, y + 1.02), (x + 2.35, y + 1.22), (x + 2.35, y + 1.3), (x - 0.5, y + 1.1)], closed=True, color="#8A6A3B", width=0.9, fill="#E7D3A6", layer=MARK)
    c.path(smooth([(x + 0.0, y + 2.3), (x + 0.75, y + 1.72), (x + 1.35, y + 1.55)], 8), color=skin, width=6.0, layer=MARK)
    c.segment((x + 1.22, y + 1.3), (x + 1.58, y + 1.92), color="ink", width=1.3, layer=MARK)


@figure("p8-12-opening-scribe", size=(FULL, 3.3), kind="drawing",
        alt="A person sits on the floor and writes with a reed on a sheet. Beside him stand a dark cake of ink and a pot. Two round lenses show the pot from near. Above, without gum, dark "
            "grains touch each other in lumps and lie at the bottom. Below, with gum, single dark grains with short green chains around them swim apart.")
def opening(c):
    page(c, FULL, 3.3)
    c.segment((0.2, 1.4), (6.9, 1.4), color="ink", width=1.2)
    scribe(c, 2.1, 1.4)
    # the cake and the pot
    c.path([(4.5, 1.42), (5.35, 1.42), (5.27, 1.8), (4.58, 1.8)], closed=True, color="ink", width=1.0, fill=SOOT, layer=FILL)
    c.path(smooth([(5.75, 1.42), (5.68, 1.75), (5.8, 2.1), (5.85, 2.2)], 6) + smooth([(6.6, 2.2), (6.65, 2.1), (6.77, 1.75), (6.7, 1.42)], 6), closed=True, color="ink", width=1.1, fill="#D9B48A", layer=FILL)
    c.path([(6.22 + 0.385 * math.cos(math.radians(a)), 2.2 + 0.1 * math.sin(math.radians(a))) for a in range(0, 360, 12)], closed=True, color="ink", width=0.9, fill=SOOT, layer=MAIN)
    words(c, 4.65, 1.05, "a cake of ink")
    words(c, 6.62, 1.05, "his pot")
    rnd = random.Random(5)
    for y, gum in ((6.1, False), (2.1, True)):
        m, r = (9.0, y), 1.85
        c.circle(m, r, color="ink", width=1.3, fill=tint(WATER, 0.84), layer=BACK)
        way = polar(m, 216 if gum else 226, r)
        c.segment((6.35, 2.3) if not gum else (6.55, 2.2), polar(m, 190, r) if gum else way, color="muted", width=0.8, layer=BACK)
        if gum:
            for k, p in enumerate(q for q in scatter(rnd, 40, (7.4, 0.5, 10.6, 3.7), 0.8, 20000) if math.dist(q, m) < 1.42):
                soot(c, *p, 0.17)
                hairs(c, *p, 0.17, 11, 0.21, seed=k, width=0.8)
        else:
            # lumps: each grain sticks to the one before it
            grains = [(8.05, 4.95), (9.2, 4.7), (10.0, 5.0)]
            for s in range(3):
                lump = [grains[s]]
                while len(lump) < 7:
                    q = polar(rnd.choice(lump), rnd.uniform(0, 180), 0.35)
                    if all(math.dist(q, o) > 0.335 for o in lump + grains) and math.dist(q, m) < 1.6 and q[1] < 5.95:
                        lump.append(q)
                grains += lump[1:]
            for p in grains:
                soot(c, *p, 0.17)
    words(c, 11.05, 6.45, "without gum", pos="right")
    words(c, 11.05, 6.0, "The grains", pos="right", colour="mutedtext")
    words(c, 11.05, 5.6, "touch and stay.", pos="right", colour="mutedtext")
    words(c, 11.05, 2.45, "with gum", pos="right")
    words(c, 11.05, 2.0, "Chains stand", pos="right", colour="mutedtext")
    words(c, 11.05, 1.6, "between them.", pos="right", colour="mutedtext")


@figure("p8-12-three-views-foam", size=(FULL, 2.75), kind="three-views",
        alt="Three pictures. Left, a glass with water below and a foam of many bubbles above. Middle, one film: a strip of water with a row of soap heads on each side and the tails outside in the gas. "
            "Right, the two faces as lines with the gap h; arrows push the faces apart, and arrows from outside press them together.")
def three_views(c):
    page(c, FULL, 2.75)
    for x, t in ((1.9, "what one sees"), (6.25, "one film between two bubbles"), (11.2, "what the signs say")):
        words(c, x, 6.65, t, size="small")
    rnd = random.Random(3)
    box = (0.75, 2.3, 3.05, 5.5)
    c.path([(0.75, 0.7), (3.05, 0.7), (3.05, 2.35), (0.75, 2.35)], closed=True, color=None, fill=tint(WATER, 0.6), layer=BACK)
    foam(c, box, scatter(rnd, 62, box, 0.27), wall=lambda h: 0.012 + 0.01 * (5.5 - h) / 3, corner=lambda h: 0.03 + 0.045 * (5.5 - h) / 3, relax=4, width=0.4)
    tumbler(c, 0.75, 0.7, 2.3, 5.3)
    c.circle((2.2, 4.35), 0.2, color=ORANGE, width=1.4, layer=MARK)
    for q, z in (((2.3, 4.52), (4.35, 5.95)), ((2.3, 4.18), (4.35, 0.75))):
        c.segment(q, z, color=ORANGE, width=0.8, dash="dashed")
    c.path([(4.35, 0.75), (8.15, 0.75), (8.15, 5.95), (4.35, 5.95)], closed=True, color="muted", width=0.8, layer=BACK)
    film(c, 0.75, 5.95, 6.8, 5.7, 14, length=0.62, r=0.12, upright=True)
    for p in ((6.25, 1.2), (6.1, 2.1), (6.45, 2.75), (6.2, 3.55), (6.4, 4.4), (6.15, 5.2)):
        sodium(c, p, 0.09)
    words(c, 4.7, 3.35, "gas", colour="mutedtext")
    words(c, 7.8, 3.35, "gas", colour="mutedtext")
    # signs
    x, h = 11.2, 0.55
    c.path([(x - h, 1.5), (x + h, 1.5), (x + h, 5.0), (x - h, 5.0)], closed=True, color=None, fill=tint(WATER, 0.72), layer=BACK)
    for s in (-1, 1):
        c.segment((x + s * h, 1.5), (x + s * h, 5.0), color=HEAD, width=2.0)
        for y in (4.4, 3.4):
            arrow(c, (x + s * 0.1, y), (x + s * (h - 0.04), y), ORANGE, 2.0)
        for y in (3.9, 2.9, 2.0):
            arrow(c, (x + s * (h + 0.75), y), (x + s * (h + 0.08), y), BLUE, 1.6)
    c.text((x, 2.45), r"$\Pi_\mathrm{d}$", color=ORANGE)
    c.arrow((x - h, 5.3), (x + h, 5.3), both=True)
    c.text((x, 5.62), "$h$")
    words(c, x, 0.98, "The push holds the gap", size="small")
    words(c, x, 0.58, "open against the suction.", size="small")


@figure("p8-12-look-here-first", size=(FULL, 2.6), kind="particles",
        alt="Two large grey grains side by side, each with a thin fur of green chains. Where they come nearest, the two furs touch. The radius of 100 nm and the coat of 10 nm are marked.")
def look_here(c):
    page(c, FULL, 2.6)
    r, t, y = 2.55, 0.255, 3.55
    a, b = (WIDTH_MID - r - t, y), (WIDTH_MID + r + t, y)
    c.path([(0.1, 0.55), (13.35, 0.55), (13.35, 6.5), (0.1, 6.5)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    for k, p in enumerate((a, b)):
        grain(c, *p, r, GRAIN, 0.55, 1.0)
        hairs(c, *p, r, 96, 0.33, seed=11 + k, width=0.9, wander=30)
    c.arrow(a, polar(a, 130, r), width=1.0)
    words(c, a[0] - 0.15, a[1] + 0.95, "100 nm", pos="right")
    words(c, b[0], b[1], "grain")
    m = WIDTH_MID
    c.path([(m, 5.9), (m, 3.75)], color=ORANGE, width=1.4, arrow="->")
    words(c, m, 6.15, "two coats, 20 nm")
    words(c, 6.72, 0.22, "to scale", colour="mutedtext")


WIDTH_MID = 2.54 * FULL / 2


@figure("p8-12-coats-touch", size=(FULL, 2.7), kind="particles",
        alt="The edges of two grey grains with long green chains that stand on them. In the middle the chains of both sides lie in one lens, which has a darker ground. Blue arrows go from above and "
            "below into the lens, and two orange arrows push the grains apart.")
def coats_touch(c):
    page(c, FULL, 2.7)
    m, y, r, t = WIDTH_MID, 3.6, 4.6, 1.85
    c.path([(0.1, 0.75), (13.35, 0.75), (13.35, 6.45), (0.1, 6.45)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    half = 1.35                              # half of the gap between the grains
    top = math.degrees(math.asin(2.85 / r))
    for s in (-1, 1):
        o = (m + s * (half + r), y)
        mid = 180 if s > 0 else 0
        arc = [polar(o, mid + top * k / 30, r) for k in range(-30, 31)]
        edge = 13.35 if s > 0 else 0.1
        c.path([*arc, (edge, arc[-1][1]), (edge, arc[0][1])], closed=True, color=None, fill=tint(GRAIN, 0.5), layer=FILL)
        c.path(arc, color=GREY, width=1.4)
        rnd = random.Random(21 + s)
        for k in range(21):
            a = mid - top + 2 * top * (k + 0.5) / 21
            way = strand(polar(o, a, r), a, 2.5 * rnd.uniform(0.85, 1.1), rnd, 30, 11)
            c.path(list(itertools.takewhile(lambda p: 0.75 < p[1] < 6.45, way)), color=COAT, width=1.3)
        words(c, m + s * 5.2, y + 1.0, "grain")
        arrow(c, (m + s * 4.6, y), (m + s * 6.1, y), ORANGE, 2.6)
    # the lens
    d, big = half + r, r + t
    z = math.sqrt(big ** 2 - d ** 2)
    ang = math.degrees(math.asin(z / big))
    lens = [polar((m - d, y), ang * k / 30, big) for k in range(-30, 31)] + [polar((m + d, y), 180 + ang * k / 30, big) for k in range(-30, 31)]
    c.path(lens, closed=True, color=COAT, width=1.0, dash="dashed", fill=tint(COAT, 0.78), layer=BACK)
    for s in (-1, 1):
        arrow(c, (m, y + s * 2.75), (m, y + s * 1.55), BLUE, 2.4, layer=MARK)
    words(c, m + 0.2, 6.75 - 0.02, "water goes in", colour=BLUE)
    words(c, m, 0.38, "In the lens there is twice as much chain in the same water.", colour="mutedtext")


@figure("p8-12-coat-against-charge", size=(FULL, 2.75), kind="graph",
        alt="A graph of energy in kT against the gap between two grains from 0 to 30 nm. The red line, a charge in much salt, goes down all the way to small gaps. The dotted line, the charge in little "
            "salt, has a hill of 47 kT near 2 nm. The green line, a coat of 10 nm, rises steeply like a wall when the gap falls below 20 nm.")
def coat_against_charge(c):
    page(c, FULL, 2.75)

    def charged(h, i):
        return push(h, i) + pull(h, a=AH)

    def coated(h):
        return coat_push(h) + pull(h, a=AH)
    peak = max((charged(k / 100, 0.01), k / 100) for k in range(30, 1000))
    assert round(peak[0]) == 47 and all(charged(k / 100, 0.7) < charged(k / 100 + 0.01, 0.7) < 0 for k in range(20, 3000)) and round(-coated(20), 1) == 0.9
    p = Paper(c, (1.5, 12.9), (1.2, 6.1), (0, 30), (-40, 80))
    p.left([-40, 0, 40, 80], "energy, in units of $k_\\mathrm{B}T$")
    p.bottom([0, 5, 10, 15, 20, 25, 30], "gap between the grains, in nm")
    c.segment(p.at(0, 0), p.at(30, 0), color="mutedtext", width=0.8)
    p.curve(lambda h: charged(h, 0.7), 0.2, 30, 500, color=RED, width=2.0)
    p.curve(lambda h: charged(h, 0.01), 0.3, 30, 500, color=RED, width=1.6, dash="dotted")
    p.curve(coated, 12, 30, 500, color=COAT, width=2.4)
    x = p.at(3.6, 47)
    words(c, x[0] + 0.25, x[1] + 0.35, "charge, 0.01 mol/L of salt", pos="right", colour=RED)
    x = p.at(3.0, -22)
    words(c, x[0], x[1], "charge, 0.7 mol/L of salt", pos="right", colour=RED)
    x = p.at(17.5, 60)
    words(c, x[0], x[1], "coat of 10 nm,", pos="right", colour=COAT)
    words(c, x[0], x[1] - 0.4, "0.7 mol/L of salt", pos="right", colour=COAT)
    arrow(c, p.at(20, -17), p.at(20, -3), "ink", 1.0)
    x = p.at(20, -22)
    words(c, x[0], x[1], "two coats")
    says(c, 13.35, 6.55, "computed")


@figure("p8-12-milk-guard", size=(FULL, 2.75), kind="particles",
        alt="Left, the edge of a ball of casein with green hairs seven times as long as the pale red band of ions at the edge. Right, small scissors for the enzyme cut the hairs near the ball, and two "
            "balls without hairs touch.")
def milk_guard(c):
    page(c, FULL, 2.75)
    # 1 nm is 0.42 cm; the ball has a radius of 100 nm, so its edge is nearly flat
    s, y, r = 0.42, 1.75, 42.0
    x0, x1 = 0.3, 7.0
    m = (x0 + x1) / 2

    def edge(x, up=0.0):
        return y - r + math.sqrt((r + up) ** 2 - (x - m) ** 2)
    c.path([(x0, 0.7), (x1, 0.7), (x1, 6.4), (x0, 6.4)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    xs = [x0 + (x1 - x0) * k / 40 for k in range(41)]
    c.path([(x, edge(x, s)) for x in xs] + [(x, edge(x)) for x in reversed(xs)], closed=True, color=None, fill=tint(RED, 0.7), layer=FILL)
    c.path([(x0, 0.7), *[(x, edge(x)) for x in xs], (x1, 0.7)], closed=True, color=None, fill=tint(GRAIN, 0.5), layer=FILL)
    c.path([(x, edge(x)) for x in xs], color=GREY, width=1.3)
    rnd = random.Random(8)
    for k in range(9):
        x = 1.35 + 4.6 * k / 8
        c.path(strand((x, edge(x)), 90, 7 * s * 1.25 * rnd.uniform(0.9, 1.1), rnd, 24, 10, 0.55), color=COAT, width=1.7)
    words(c, m, 1.1, "a ball of casein", pos="center")
    c.arrow((6.72, edge(6.7)), (6.72, edge(6.7) + 7 * s), both=True, width=1.0)
    words(c, 6.6, 5.2, "hair, 7 nm", pos="left")
    words(c, 0.45, 6.05, "cloud of ions, 1 nm", pos="right", colour=RED)
    c.segment((1.25, 5.85), (0.98, edge(1) + 0.25), color=RED, width=0.9)
    words(c, m, 0.32, "to scale", colour="mutedtext")
    # the enzyme
    c.path([(7.5, 0.7), (13.2, 0.7), (13.2, 6.4), (7.5, 6.4)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    p = (9.1, 4.75)
    grain(c, *p, 0.85, GRAIN, 0.5, 1.0)
    hairs(c, *p, 0.85, 26, 0.42, seed=4, width=1.1, only=(130, 335), start=6)
    rnd = random.Random(2)
    for q, a in (((10.6, 5.75), 40), ((10.75, 4.9), -10), ((10.15, 6.05), 70), ((10.95, 5.35), 110)):
        c.path(strand(q, a, 0.42, rnd), color=COAT, width=1.1)
    for a in (28, -14):                       # scissors at the edge of the ball
        q = polar(p, 42, 1.0)
        c.path([polar(q, 132 + a, 0.42), q, polar(q, -48 + a, 0.62)], color="ink", width=1.6, layer=MARK)
        c.circle(polar(q, -48 + a, 0.76), 0.14, color="ink", width=1.5, layer=MARK)
    words(c, 11.35, 4.25, "the enzyme cuts", pos="center")
    arrow(c, (9.6, 3.55), (10.1, 2.85), "ink", 1.4)
    for q in ((9.65, 1.75), (11.15, 1.9)):
        grain(c, *q, 0.75, GRAIN, 0.5, 1.0)
    words(c, 12.45, 1.15, "curd")
    words(c, 10.35, 0.32, "a drawing, not to scale", colour="mutedtext")


@figure("p8-12-coat-lets-down", size=(FULL, 2.3), kind="particles",
        alt="Left, two grains with long green chains that stand out into the water; the grains stay apart. Right, the chains lie flat on the grains in lumps, and the two grains stick together.")
def lets_down(c):
    page(c, FULL, 2.3)
    for x0, t in ((0.1, "water that the chains like"), (6.85, "water that they do not like")):
        c.path([(x0, 0.75), (x0 + 6.5, 0.75), (x0 + 6.5, 5.65), (x0, 5.65)], closed=True, color=None, fill=tint(WATER, 0.88 if x0 < 1 else 0.94), layer=BACK)
        words(c, x0 + 3.25, 0.38, t)
    for k, x in enumerate((1.75, 4.85)):
        grain(c, x, 3.2, 0.85, GRAIN, 0.5, 1.0)
        hairs(c, x, 3.2, 0.85, 26, 0.95, seed=31 + k, width=1.2, wander=24)
    rnd = random.Random(6)
    for x, a0 in ((9.05, 0), (11.05, 180)):
        for q in range(0, 360, 6):          # the flat layer
            c.circle(polar((x, 3.2), q, 0.92 + 0.05 * math.sin(math.radians(5 * q))), 0.11, color=None, fill=tint(COAT, 0.72), layer=FILL)
        grain(c, x, 3.2, 0.85, GRAIN, 0.5, 1.0)
        for k in range(16):
            a = 22.5 * k + a0
            c.path(smooth([polar((x, 3.2), a + 4.2 * j, 0.87 + 0.1 * rnd.random() + (0.05 if j % 2 else 0)) for j in range(8)], 6), color=COAT, width=1.3)
    words(c, 10.05, 4.85, "They stick.")
    words(c, 3.35, 5.2, "They stay apart.")


@figure("p8-12-check-salt-and-coat", size=(FULL, 2.45), kind="drawing",
        alt="Three glasses with the same dark grains in water, each with a spoon of salt above it. In the first glass the grains have red minus signs, in the second long green chains, in the third chains so "
            "short that they are hardly seen.")
def check_salt(c):
    page(c, FULL, 2.45)
    spots = [(0.7, 0.75), (1.75, 1.0), (2.75, 0.7), (0.85, 1.95), (2.0, 2.1), (2.85, 1.7)]
    for k, (t, u) in enumerate((("1", "a charge"), ("2", "a coat, no charge"), ("3", "a coat that is too thin"))):
        x, y = 0.55 + 4.4 * k, 1.05
        vessel(c, x, y, 3.5, 3.4, 2.75, WATER, 0.86)
        for j, (a, b) in enumerate(spots):
            q = (x + a, y + b)
            grain(c, *q, 0.27, GRAIN, 0.4, 0.8)
            if k == 0:
                for i in range(7):
                    v = polar(q, 360 * i / 7 + 20, 0.37)
                    c.segment((v[0] - 0.055, v[1]), (v[0] + 0.055, v[1]), color=RED, width=1.2)
            else:
                hairs(c, *q, 0.27, 15 if k == 1 else 13, 0.3 if k == 1 else 0.07, seed=7 * k + j, width=0.9)
        # the spoon
        sx, sy = x + 1.55, y + 4.35
        c.path([(sx + 0.42 * math.cos(math.radians(a)), sy + 0.17 * math.sin(math.radians(a))) for a in range(0, 360, 12)], closed=True, color="ink", width=1.0, fill="#D7DCE2", layer=FILL)
        c.segment((sx + 0.4, sy + 0.04), (sx + 1.75, sy + 0.5), color="ink", width=2.0)
        for j in range(9):
            c.circle((sx - 0.27 + 0.068 * j, sy + 0.05 + 0.07 * math.sin(math.pi * j / 8)), 0.05, color="ink", width=0.4, fill="white", layer=MARK)
        for j, (a, b) in enumerate(((-0.2, -0.32), (0.05, -0.45), (0.2, -0.3), (-0.05, -0.62))):
            c.circle((sx + a, sy + b), 0.045, color="ink", width=0.4, fill="white", layer=MARK)
        words(c, x + 1.75, 0.66, f"glass {t}")
        words(c, x + 1.75, 0.26, u, colour="mutedtext")


@figure("p8-12-left-out-room", size=(FULL, 2.75), kind="particles",
        alt="Two large grey grains with a pale rim around each, in water with many green coils. The two rims overlap in a lens between the grains. The middles of all coils lie outside the rims, and arrows from both "
            "sides push the grains together.")
def left_out(c):
    page(c, FULL, 2.75)
    c.path([(0.1, 0.1), (13.35, 0.1), (13.35, 6.9), (0.1, 6.9)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    m, y, r, d = WIDTH_MID, 3.5, 1.7, 0.5
    gap = 0.4
    a, b = (m - r - gap / 2, y), (m + r + gap / 2, y)
    for p in (a, b):
        c.circle(p, r + d, color=None, fill=tint(ORANGE, 0.86), layer=BACK)
    z, big = r + gap / 2, r + d
    ang = math.degrees(math.acos(z / big))
    c.path([polar(a, ang * k / 30, big) for k in range(-30, 31)] + [polar(b, 180 + ang * k / 30, big) for k in range(-30, 31)], closed=True, color=ORANGE, width=1.0, fill=tint(ORANGE, 0.5), layer=FILL)
    for p in (a, b):
        c.circle(p, big, color=ORANGE, width=0.9, dash="dashed")
        grain(c, *p, r, GRAIN, 0.5, 1.0)
    rnd = random.Random(12)
    k = 0
    for p in scatter(rnd, 60, (0.6, 0.6, 12.85, 6.4), 0.95, 40000):
        if min(math.dist(p, a), math.dist(p, b)) >= big + 0.02 and not (4.6 < p[0] < 8.9 and p[1] > 5.6):
            k += 1
            coil(c, *p, 0.45, seed=k, width=0.9)
            c.circle(p, 0.05, color="ink", width=0.4, fill="ink", layer=MARK)
    for p, s in ((a, 1), (b, -1)):
        arrow(c, (p[0] - s * 1.35, y), (p[0] - s * 0.25, y), ORANGE, 2.6)
    words(c, m, 6.45, "Here the rims overlap.")
    c.path([(m, 6.2), (m, y + 1.0)], color="ink", width=0.9, arrow="->")


@figure("p8-12-little-coats-much-pulls", size=(FULL, 2.7), kind="graph",
        alt="A sketched curve of the time that grains stay apart against the amount of chains. It starts low, falls a little more with few chains, rises to a high flat top with full coats, and falls again with "
            "many free coils. Four small pictures below show touching grains, grains tied by a chain, grains with full coats, and grains pushed together by coils.")
def little_much(c):
    page(c, FULL, 2.7)
    x0, x1, y0 = 0.9, 13.0, 3.1
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, 6.5)], arrow="->", width=1.0)
    words(c, 1.1, 6.45, "time that the grains stay apart", pos="right")
    pts = smooth([(0.95, 3.95), (1.9, 3.75), (3.4, 3.32), (4.7, 3.42), (5.7, 4.6), (6.7, 5.75), (8.1, 5.9), (9.4, 5.75), (10.4, 4.6), (11.4, 3.7), (12.9, 3.4)], 10)
    c.path(pts, color=COAT, width=2.4)
    words(c, 13.3, 2.82, "amount of chains", pos="left", colour="mutedtext")
    y = 1.6
    # none
    for p in ((1.55, y), (2.2, y + 0.12), (1.85, y - 0.55)):
        grain(c, *p, 0.33, GRAIN, 0.45, 0.8)
    # few: one chain on two grains
    for p in ((4.3, y + 0.2), (5.45, y - 0.25)):
        grain(c, *p, 0.33, GRAIN, 0.45, 0.8)
    c.path(smooth([(3.95, y + 0.35), (4.2, y + 0.6), (4.62, y + 0.5), (4.85, y + 0.12), (4.95, y - 0.2), (5.2, y + 0.05), (5.5, y + 0.14), (5.85, y - 0.1)], 8), color=COAT, width=1.5)
    c.path(smooth([(4.1, y - 0.12), (4.4, y - 0.25), (4.75, y - 0.3), (5.0, y - 0.55), (5.3, y - 0.62), (5.65, y - 0.52)], 8), color=COAT, width=1.5)
    # full coats
    for j, p in enumerate(((7.45, y + 0.15), (8.9, y - 0.2))):
        grain(c, *p, 0.33, GRAIN, 0.45, 0.8)
        hairs(c, *p, 0.33, 20, 0.36, seed=50 + j, width=1.0)
    # much
    for p in ((11.55, y), (12.23, y - 0.05)):
        grain(c, *p, 0.33, GRAIN, 0.45, 0.8)
    for j, p in enumerate(((10.75, y + 0.35), (10.8, y - 0.45), (11.6, y - 0.75), (12.35, y - 0.8), (13.0, y - 0.35), (12.95, y + 0.4), (12.1, y + 0.75), (11.35, y + 0.75))):
        coil(c, *p, 0.24, seed=70 + j, width=0.7, n=18)
    for x, t in ((1.85, "none"), (4.9, "too few"), (8.2, "enough"), (11.9, "too many")):
        words(c, x, 0.28, t)
    says(c, 13.35, 6.45, "our sketch, not measured")


assert abs(debye(0.7) - 0.36) < 0.01 and KT > 0 and MUD and EDGE and SOOT
