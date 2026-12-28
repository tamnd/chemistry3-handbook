"""I3, Chapter 11: the loops and the wheels. fig:cbn-outer-loop, fig:cbn-check-iodide, fig:cbn-wheel, fig:cbn-walk, fig:cbn-sum, fig:cbn-check-missing,
fig:cbn-queue, fig:cbn-promoter, fig:cbn-less-water, fig:cbn-aldehyde-wheel, fig:cbn-part."""

import math

from _i3 import GIFT, HYDROGEN, METAL, OTHER, PHOSPHINE, SHORE, bold, ce, page, panel, say
from _i3_11 import CARBONYL, IODINE, METHYL, RHODIUM, STATION, WATER, around, road, total, touch
from _i3_wheel import ring, spot, station, wheel
from chb.figlib import FULL, figure, tint

MAKES = "#15803D"                                                       # what leaves as the product


def card(c, p, words, hue=IODINE, w=1.9, h=0.8, fill=None, dash="solid"):
    c.rounded_rect(p[0] - w / 2, p[1] - h / 2, p[0] + w / 2, p[1] + h / 2, 0.14, color=hue, width=1.4, fill=fill or tint(hue, 0.9), dash=dash)
    if words is None:
        say(c, *p, r"\textbf{?}", size="Large", color="#B45309")
    else:
        say(c, *p, ce(words))


def loop(c, names, partners=True):
    """The loop of iodine round a box for the metal. names are the three places from the left over the top to the right."""
    left, top, right = (2.1, 2.9), (6.73, 5.0), (11.36, 2.9)
    for p, name in zip((left, top, right), names, strict=True):
        card(c, p, name, dash="solid" if name else "dashed", fill=None if name else "white")
    f = road(c, (2.1, 3.4), (5.7, 5.05), 0.75, IODINE)
    g = road(c, (7.76, 5.05), (11.36, 3.4), 0.75, IODINE)
    c.rounded_rect(4.75, 0.35, 8.71, 1.95, 0.18, color=METAL, width=1.6, fill=tint(METAL, 0.85))
    say(c, 6.73, 1.42, "the metal")
    say(c, 6.73, 0.86, "with its own wheel", size="small", color="mutedtext")
    road(c, (11.36, 2.42), (8.8, 1.15), 0.55, METAL)
    road(c, (4.66, 1.15), (2.1, 2.42), 0.55, METAL)
    if partners:
        touch(c, f(0.3), (1.5, 5.1), "H2O", hue=WATER, bend=-0.12)
        touch(c, f(0.68), (3.6, 5.95), "CH3COOH", True, MAKES, bend=0.12)
        touch(c, g(0.32), (9.9, 5.95), "CH3OH", hue=METHYL, bend=-0.12)
        touch(c, g(0.72), (12.2, 5.0), "H2O", True, WATER, bend=0.12)
        say(c, 6.73, 2.75, ce("CO") + " goes in", color=CARBONYL)
        c.arrow((6.73, 2.5), (6.73, 2.02), color=CARBONYL, width=1.6)


@figure("i3-11-outer-loop", size=(FULL, 2.5), aspect="auto", kind="mechanism",
        alt="A loop of three iodine compounds round a box for the metal. Hydrogen iodide takes methanol, water leaves, and iodomethane forms. It goes to the metal. Acetyl iodide comes out. It "
            "takes water, acetic acid leaves, and hydrogen iodide is back. Carbon monoxide goes into the box.")
def outer(c):
    page(c, FULL, 2.5)
    loop(c, ("CH3COI", "HI", "CH3I"))


@figure("i3-11-check-where-is-iodide", size=(FULL, 2.15), aspect="auto", kind="mechanism",
        alt="The same loop with three empty cards with a question mark. The box in the middle is the metal. No partner is named.")
def check_loop(c):
    page(c, FULL, 2.15)
    loop(c, (None, None, None), partners=False)


@figure("i3-11-whole-wheel", size=(FULL, 3.55), aspect="auto", kind="mechanism",
        alt="Two loops. The inner ring has four complexes of rhodium: [Rh(CO)2I2]- with 16 electrons, rhodium one; [CH3Rh(CO)2I3]- with 18; [(CH3CO)Rh(CO)I3]- with 16; [(CH3CO)Rh(CO)2I3]- with 18, "
            "rhodium three in these. The outer loop goes from acetyl iodide over hydrogen iodide to iodomethane. Iodomethane goes into the ring, carbon monoxide too, and acetyl iodide comes out.")
def whole(c):
    page(c, FULL, 3.55)
    o, rx, ry = (6.73, 3.05), 4.3, 2.3
    c.path([spot(o, rx, ry, 3 * k) for k in range(120)], color=None, fill="#F1F5F9", closed=True)
    wheel(c, o, rx, ry, RHODIUM, w=3.5, mark=0)
    left, top, right = (1.45, 6.25), (6.73, 8.05), (12.0, 6.25)
    for p, name in zip((left, top, right), ("CH3COI", "HI", "CH3I"), strict=True):
        card(c, p, name)
    f = road(c, (1.45, 6.75), (5.7, 8.1), 0.7, IODINE)
    g = road(c, (7.76, 8.1), (12.0, 6.75), 0.7, IODINE)
    touch(c, f(0.55), (4.2, 6.7), "H2O", hue=WATER, bend=0.12)
    touch(c, f(0.42), (1.15, 8.45), "CH3COOH", True, MAKES, bend=-0.1, gap=0.95)
    touch(c, g(0.45), (9.25, 6.7), "CH3OH", hue=METHYL, bend=-0.12)
    touch(c, g(0.6), (12.3, 8.35), "H2O", True, WATER, bend=0.1)
    q = spot(o, rx, ry, 42)
    road(c, (12.0, 5.77), (q[0] + 0.05, q[1] + 0.05), 0.35, IODINE)
    q = spot(o, rx, ry, 138)
    road(c, (q[0] - 0.05, q[1] + 0.05), (1.45, 5.77), 0.35, IODINE)
    touch(c, spot(o, rx, ry, 222), (1.5, 0.75), "CO", hue=CARBONYL, bend=-0.12)
    for a, words in ((52, "1"), (-45, "2"), (225, "3"), (128, "4")):
        say(c, *spot(o, rx - 0.55, ry - 0.45, a), words, color="mutedtext")
    say(c, 10.35, 1.0, "methyl moves over", pos="right", color=METHYL, size="small")
    say(c, *o, "rhodium", color="mutedtext")


@figure("i3-11-walk-the-rhodium-wheel", size=(FULL, 2.8), aspect="auto", kind="mechanism",
        alt="On the left a small ring with the counts 16, 18, 16 and 18. The third one is marked. On the right its complex: rhodium with an acetyl group, one carbon monoxide, three iodine atoms and "
            "one empty place, 16 electrons, rhodium three.")
def walk(c):
    page(c, FULL, 2.8)
    o, r = (3.4, 3.45), 2.2
    ring(c, o, r, r, [90, 0, -90, 180], [(0.45, 0.45)] * 4)
    for k, (_, n, _) in enumerate(RHODIUM):
        p = spot(o, r, r, 90 - 90 * k)
        c.circle(p, 0.45, fill=tint(GIFT, 0.8) if k == 2 else "white", color=METAL, width=2.2 if k == 2 else 1.3)
        say(c, *p, bold(str(n)) if k == 2 else str(n))
    touch(c, spot(o, r + 0.05, r + 0.05, 45), (6.0, 6.0), "CH3I", hue=IODINE, bend=0.12)
    touch(c, spot(o, r + 0.05, r + 0.05, 225), (0.85, 0.9), "CO", hue=CARBONYL, bend=0.12)
    touch(c, spot(o, r + 0.05, r + 0.05, 135), (1.05, 6.2), "CH3COI", True, IODINE, bend=0.12, gap=0.4)
    say(c, *o, "electrons", color="mutedtext")
    panel(c, 7.1, 0.15, 13.3, 6.98, ce(RHODIUM[2][0]))
    around(c, (10.2, 3.55), "Rh", STATION[2], far=1.42, r=0.36, size="normalsize")
    assert total(STATION[2]) == 16
    say(c, 10.2, 1.2, "The two carbon atoms have met.")
    say(c, 10.2, 0.6, "16 electrons, rhodium(III)")


SIX = ((("CH3OH", "HI"), ("CH3I", "H2O")), (("CH3I",), ()), ((), ()), (("CO",), ()), ((), ("CH3COI",)), (("CH3COI", "H2O"), ("CH3COOH", "HI")))


@figure("i3-11-sum-of-two-loops", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="Six steps, each with what it takes and what it makes. Hydrogen iodide, iodomethane, water and acetyl iodide are made once and used once, and they stand on grey. Methanol, carbon monoxide "
            "and acetic acid have no partner. The sum is methanol and carbon monoxide to acetic acid.")
def both(c):
    page(c, FULL, 2.75)
    names = ("make iodomethane", "it adds to rhodium", "methyl moves over", "a carbon monoxide comes", "acetyl and iodine leave", "water takes it apart")
    takes, makes = [x for a, _ in SIX for x in a], [x for _, b in SIX for x in b]
    left = [x for x in takes if x not in makes], [x for x in makes if x not in takes]
    assert left == (["CH3OH", "CO"], ["CH3COOH"])
    X = (5.75, 7.65, 9.95, 12.1)
    say(c, 6.7, 6.6, bold("takes"))
    say(c, 11.0, 6.6, bold("makes"))
    for k, (name, (a, b)) in enumerate(zip(names, SIX, strict=True)):
        y = 5.9 - 0.76 * k
        say(c, 0.2, y, f"{k + 1}.", pos="right", color="mutedtext")
        say(c, 0.75, y, name, pos="right")
        c.arrow((8.5, y), (9.05, y), color=METAL, width=1.2)
        for xs, things in ((X[:2], a), (X[2:], b)):
            for x, thing in zip(xs, things, strict=False):
                free = thing in left[0] + left[1]
                hue = MAKES if thing == "CH3COOH" else GIFT if free else SHORE
                c.rounded_rect(x - 0.88, y - 0.3, x + 0.88, y + 0.3, 0.1, color=hue, width=1.5 if free else 0.8, fill="white" if free else "#E2E8F0")
                say(c, x, y, ce(thing), color=hue if free else "ink")
    c.segment((0.2, 1.5), (13.2, 1.5), color="ink", width=1.0)
    say(c, 0.2, 0.85, "the sum", pos="right", color="mutedtext")
    say(c, 6.7, 0.85, ce("CH3OH") + r"$\; + \;$" + ce("CO"))
    c.arrow((8.5, 0.85), (9.05, 0.85), color=METAL, width=1.4)
    say(c, 9.95, 0.85, ce("CH3COOH"))


@figure("i3-11-check-missing-station", size=(FULL, 2.55), aspect="auto", kind="mechanism",
        alt="A wheel with four stations for ethanol: [Rh(CO)2I2]- with 16 electrons, [C2H5Rh(CO)2I3]- with 18, a dashed card with a question mark, and [(C2H5CO)Rh(CO)2I3]- with 18.")
def missing(c):
    page(c, FULL, 2.55)
    row = [RHODIUM[0], ("[C2H5Rh(CO)2I3]^-", 18, "III"), None, ("[(C2H5CO)Rh(CO)2I3]^-", 18, "III")]
    o = (6.73, 3.25)
    wheel(c, o, 4.6, 2.5, row, w=3.8, dash=(2,))
    say(c, *o, "a wheel for ethanol", color="mutedtext")


@figure("i3-11-queue-at-one-door", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four rooms in a row, each with a door to the next one. In the first room, the square, 97 of 100 dots stand before a door that is nearly closed. The other three rooms hold one dot each, and "
            "their doors stand open.")
def queue(c):
    page(c, FULL, 2.5)
    wide, x = (5.2, 2.55, 2.55, 2.55), 0.13
    crowd = (97, 1, 1, 1)
    assert sum(crowd) == 100
    names = (("the square", "16"), ("methyl", "18"), ("acetyl", "16"), ("acetyl, full", "18"))
    for k, (w, n) in enumerate(zip(wide, crowd, strict=True)):
        c.rounded_rect(x, 1.5, x + w, 5.3, 0.05, color=METAL, width=1.6, fill=tint(GIFT, 0.94) if k == 0 else "white")
        for j in range(n):
            p = (x + 0.42 + 0.39 * (j // 9), 5.0 - 0.39 * (j % 9)) if n > 1 else (x + w / 2, 2.2)
            c.circle(p, 0.13, fill=tint(METAL, 0.35), color=METAL, width=0.9)
        say(c, x + w / 2, 1.05, names[k][0])
        say(c, x + w / 2, 0.5, str(n), color="mutedtext")
        x += w
    x = 0.13
    for k, w in enumerate(wide):                                        # the doors, after all walls
        d = x + w
        c.segment((d, 2.6), (d, 4.2), color="white", width=5.0)
        hue = MAKES if k else OTHER
        if k:
            c.segment((d, 4.2), (d - 0.62, 4.6), color=hue, width=3.0)
        else:
            c.segment((d, 3.5), (d, 4.2), color=hue, width=4.0)
            c.segment((d, 2.6), (d, 3.3), color=hue, width=4.0)
        c.arrow((d - 0.5, 3.4), (d + (0.5 if k < 3 else 0.35), 3.4), color=hue, width=1.8)
        x += w
    say(c, 5.33, 5.75, "opens rarely", color=OTHER)
    say(c, 10.4, 5.75, "stand open", color=MAKES)


@figure("i3-11-promoter-takes-iodide", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="In the upper row the full complex of iridium with methyl loses an iodide, has an empty place, and takes a carbon monoxide: three of them sit on it now, and it has no charge. Below, a complex "
            "of ruthenium with an empty place takes the iodide and later gives it back to the loop outside.")
def promoter(c):
    page(c, FULL, 2.7)
    B = {"up": "CH3", "down": "I", "nw": "CO", "ne": "CO", "sw": "I", "se": "I"}
    open_, T = {**B, "se": ""}, {**B, "se": "CO"}
    assert total(B) == 18 and total(open_, 0) == 16 and total(T, 0) == 18
    xs = (1.75, 6.6, 11.5)
    for x, near, name in zip(xs, (B, open_, T), ("[CH3Ir(CO)2I3]^-", None, "CH3Ir(CO)3I2"), strict=True):
        around(c, (x, 4.75), "Ir", near, far=1.05, r=0.29)
        say(c, x, 3.0, ce(name) if name else "one place is free")
    c.arrow((3.35, 4.75), (5.0, 4.75), color=METAL, width=2.0)
    c.arrow((8.2, 4.75), (9.9, 4.75), color=METAL, width=2.0)
    touch(c, (9.0, 4.85), (9.0, 6.35), "CO", hue=CARBONYL, bend=0.0)
    f = road(c, (4.1, 4.65), (4.1, 1.75), 0.0, IODINE)
    say(c, f(0.3)[0] + 0.2, f(0.3)[1], ce("I^-"), pos="right", color=IODINE)
    c.rounded_rect(1.9, 0.3, 6.3, 1.65, 0.18, color=PHOSPHINE, width=1.5, fill=tint(PHOSPHINE, 0.9))
    say(c, 4.1, 1.25, "ruthenium, no charge")
    say(c, 4.1, 0.7, "has room for one iodide", size="small", color="mutedtext")
    c.arrow((6.4, 0.98), (8.5, 0.98), color=IODINE, width=1.8)
    say(c, 7.42, 1.38, ce("I^-") + " later", color=IODINE)
    say(c, 8.65, 0.98, "back into the loop outside", pos="right")


@figure("i3-11-less-water", size=(FULL, 2.5), aspect="auto", kind="mechanism",
        alt="A hundred carbon monoxide come to rhodium. By the main door more than 85 become acetic acid. By the side door the rest go with water and become carbon dioxide and hydrogen.")
def water(c):
    page(c, FULL, 2.5)
    for y0, y2, n, hue in ((3.3, 5.0, 85, MAKES), (2.3, 1.2, 15, OTHER)):
        w = 2.0 * n / 100
        a, b = (3.65, y0), (9.0, y2)
        up = [(a[0] + (b[0] - a[0]) * k / 40, a[1] + (b[1] - a[1]) * (1 - math.cos(math.pi * k / 40)) / 2) for k in range(41)]
        c.path([(x, y + w / 2) for x, y in up] + [(x, y - w / 2) for x, y in reversed(up)], color=None, fill=tint(hue, 0.7), closed=True)
        c.path([(9.0, y2 - w / 2 - 0.2), (9.0, y2 + w / 2 + 0.2), (9.55, y2)], color=None, fill=tint(hue, 0.7), closed=True)
    c.rounded_rect(0.2, 2.1, 3.65, 4.2, 0.18, color=CARBONYL, width=1.6, fill=tint(CARBONYL, 0.88))
    say(c, 1.92, 3.5, "100 " + ce("CO"))
    say(c, 1.92, 2.85, "come to rhodium", size="small", color="mutedtext")
    say(c, 9.7, 5.3, "more than 85: " + ce("CH3COOH"), pos="right")
    say(c, 9.7, 4.7, "the wheel", pos="right", size="small", color="mutedtext")
    say(c, 9.7, 1.5, "the rest: " + ce("CO2") + " and " + ce("H2"), pos="right")
    say(c, 9.7, 0.9, "the side door", pos="right", size="small", color="mutedtext")
    q = (6.3, 1.62)
    touch(c, q, (5.2, 0.6), "H2O", hue=WATER, bend=0.1)


ALDEHYDE = (("HRh(CO)L2", 16, "I"), ("HRh(CO)(RCH=CH2)L2", 18, "I"), ("RC2H4Rh(CO)L2", 16, "I"), ("RC2H4Rh(CO)2L2", 18, "I"), ("RC2H4CORh(CO)L2", 16, "I"), ("RC2H4CORh(H)2(CO)L2", 18, "III"))


@figure("i3-11-aldehyde-wheel", size=(FULL, 3.5), aspect="auto", kind="mechanism",
        alt="A wheel with six stations. HRh(CO)L2 has 16 electrons. The alkene comes, 18. Hydrogen goes over, an alkyl complex, 16. Carbon monoxide comes, 18. The chain moves over to it, 16. Hydrogen "
            "comes, 18, rhodium three. The aldehyde leaves. The complex HRh(CO)L3 with 18 stands beside the wheel at the top right.")
def aldehyde(c):
    page(c, FULL, 3.5)
    o, rx, ry, w, h = (6.2, 3.75), 4.05, 3.0, 3.75, 1.06
    angles = [90, 28, -28, -90, -152, 152]
    ring(c, o, rx, ry, angles, [(w / 2, h / 2)] * 6)
    at = [spot(o, rx, ry, a) for a in angles]
    for k, (p, s) in enumerate(zip(at, ALDEHYDE, strict=True)):
        station(c, p, s, w, h, fill=tint(GIFT, 0.86) if s[2] == "III" else "white")
        say(c, p[0] - w / 2 + 0.25, p[1] - 0.24, str(k + 1), size="small", color=OTHER)
    station(c, (11.7, 8.1), ("HRh(CO)L3", 18, "I"), 2.7, 1.06, fill=tint(PHOSPHINE, 0.88), hue=PHOSPHINE)
    for a, b in (((9.2, 7.45), (10.25, 7.9)), ((9.2, 7.45), (8.15, 7.0))):
        c.arrow(a, b, color=PHOSPHINE, width=1.8)
    say(c, 9.0, 7.95, "L", color=PHOSPHINE)
    touch(c, spot(o, rx + 0.05, ry + 0.05, 57), (11.2, 6.45), "RCH=CH2", hue=METHYL, bend=0.1, gap=0.9)
    touch(c, spot(o, rx + 0.05, ry + 0.05, -58), (10.6, 0.75), "CO", hue=CARBONYL, bend=-0.1)
    touch(c, spot(o, rx + 0.05, ry + 0.05, 180), (0.35, 3.75), "H2", hue=HYDROGEN, bend=0.0)
    touch(c, spot(o, rx + 0.05, ry + 0.05, 123), (1.5, 7.6), "RC2H4CHO", True, MAKES, bend=0.1, gap=0.6)
    say(c, 10.4, 3.75, "H goes over", pos="right", size="small", color="mutedtext")
    say(c, 2.6, 0.95, "the chain moves over", size="small", color="mutedtext")
    say(c, *o, r"L is a phosphine", color="mutedtext")


def chain(c, p, atoms, bonds, long=0.95):
    """A chain of carbon atoms. atoms is {name: (x, y, words)} with p as zero."""
    at = {k: (p[0] + x * long, p[1] + y * long) for k, (x, y, _) in atoms.items()}
    for a, b in bonds:
        c.segment(at[a], at[b], color=METAL, width=2.0)
    for k, (_, _, words) in atoms.items():
        hue = HYDROGEN if words == "H" else METAL
        w = 0.24 + 0.11 * len(words)
        c.rounded_rect(at[k][0] - w, at[k][1] - 0.24, at[k][0] + w, at[k][1] + 0.24, 0.1, color=None, fill="white")
        say(c, *at[k], ce(words), color=hue)
    return at


@figure("i3-11-straight-or-branched", size=(FULL, 2.85), aspect="auto", kind="mechanism",
        alt="In the middle rhodium holds a hydrogen atom and the alkene R-CH=CH2. Upper way: hydrogen goes to the inner carbon atom, rhodium sits at the end of the chain, and the aldehyde is straight. "
            "Lower way: hydrogen goes to the end, rhodium sits in the middle, and the aldehyde is branched.")
def part(c):
    page(c, FULL, 2.85)
    p = (1.6, 3.6)
    c.rounded_rect(0.1, 2.0, 3.9, 5.2, 0.15, color=METAL, width=1.3, fill="white")
    c.segment(p, (p[0] - 0.75, p[1] + 0.95), color=METAL, width=2.0)
    say(c, p[0] - 0.9, p[1] + 1.15, "H", color=HYDROGEN)
    a, b = (2.75, 4.2), (2.75, 3.05)
    for d in (-0.05, 0.05):
        c.segment((a[0] + d, a[1] - 0.25), (b[0] + d, b[1] + 0.25), color=METAL, width=1.7)
    c.segment((p[0] + 0.35, p[1]), (2.62, 3.62), color=GIFT, width=2.0, dash="dashed")
    say(c, a[0] - 0.02, a[1], ce("CH-R"), pos="center")
    say(c, b[0], b[1], ce("CH2"))
    c.circle(p, 0.36, fill=tint(METAL, 0.7), color=METAL, width=1.4)
    say(c, *p, "Rh")
    for y, s, title, metal, alde, hue in ((5.45, 1, "H to the inner carbon atom", "Rh-CH2-CH2-R", "OHC-CH2-CH2-R", GIFT),
                                          (1.55, -1, "H to the end", "Rh-CH(CH3)-R", "OHC-CH(CH3)-R", OTHER)):
        c.arrow((4.0, 3.6 + 0.9 * s), (5.15, y - 0.35 * s), color=hue, width=2.0)
        c.rounded_rect(5.25, y - 0.62, 8.75, y + 0.62, 0.15, color=hue, width=1.4, fill=tint(hue, 0.92))
        say(c, 7.0, y, ce(metal))
        say(c, 7.0, y + 1.0, title, size="small", color="mutedtext")
        c.arrow((8.85, y), (9.65, y), color=hue, width=2.0)
        c.rounded_rect(9.75, y - 0.62, 13.35, y + 0.62, 0.15, color=hue, width=1.4, fill="white")
        say(c, 11.55, y, ce(alde))
        say(c, 11.55, y + 1.0, "straight" if s > 0 else "branched", color=hue)
