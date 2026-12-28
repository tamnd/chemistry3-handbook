"""P8, Chapter 7: the drawings."""

import random

from _p8_07 import METAL, STONE, block, coat, pressure, ring, spot, tube
from _p8_seats import FILL, FULL, GREY, INK, PRICE, PULL, PUSH, SEAT, WATER, ball, card, figure, lines, math, np, page, tint, way, words

CARBON, HYDROGEN, OXYGEN = "#4B5563", "#F3F4F6", "#C2413B"
BRICK = "#C98B6B"


def chain(c, spots, s, back=()):
    """A molecule of carbon atoms (dark) with hydrogen (pale) drawn as balls. spots are in units of s; back holds the pale ones."""
    for x, y in back:
        c.circle((x, y), 0.55 * s, color=INK, fill=HYDROGEN, width=0.7)
    for x, y in spots:
        c.circle((x, y), 0.78 * s, color=INK, fill=tint(CARBON, 0.35), width=1.0)


def hexane(c, x, y, s):
    """Six carbon atoms in a zigzag, seen from the side. s is a length of 0.1 nm; the chain lies along x."""
    pts = [(x + 1.27 * s * k, y + (0.42 if k % 2 else -0.42) * s) for k in range(6)]
    back = [(a, b + (1.15 if b > y else -1.15) * s) for a, b in pts] + [(pts[0][0] - 1.0 * s, pts[0][1] + 0.35 * s), (pts[-1][0] + 1.0 * s, pts[-1][1] - 0.35 * s)]
    chain(c, pts, s, back)
    return pts


def bunch(c, x, y, s):
    """2,2-dimethylbutane: one carbon atom with four neighbours, and one of them carries another one."""
    arms = [(math.cos(t), math.sin(t)) for t in (math.pi * 0.5, math.pi * 1.17, math.pi * 1.62)]
    pts = [(x + 1.5 * s * u, y + 1.5 * s * v) for u, v in arms]
    e1 = (x + 1.45 * s, y + 0.45 * s)
    e2 = (x + 2.6 * s, y - 0.45 * s)
    back = [(x + 2.35 * s * math.cos(t), y + 2.35 * s * math.sin(t)) for t in (1.2, 1.95, 3.35, 4.05, 4.75, 5.4)]
    back += [(e1[0] + 0.3 * s, e1[1] + 1.05 * s), (e2[0] + 0.95 * s, e2[1] + 0.4 * s), (e2[0] + 0.5 * s, e2[1] - 0.95 * s)]
    chain(c, [*pts, e2, e1, (x, y)], s, back)


@figure("p8-07-opening-door", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="A wall of oxygen atoms with an opening half a nanometre wide. Above, a straight chain of six carbon atoms goes through the opening. Below, a bunch of six carbon atoms is too thick and stays outside.")
def opening(c):
    """P8, Chapter 7, fig:por-opening. 1 nm is 4 cm on the page."""
    page(c, FULL, 3.6)
    s = 0.4
    for y, kind in ((6.6, "in"), (2.38, "out")):
        half, wall = 0.25 * 10 * s, 5.6
        for side in (1, -1):
            for k in range(2):
                yy = y + side * (half + 0.55 + 1.12 * k)
                if k and (kind == "in" or side > 0):
                    continue
                for j in range(2):
                    spot(c, wall + 1.12 * j, yy, 0.55, fill=tint(OXYGEN, 0.45))
        c.segment((wall + 2.05, y - half), (wall + 2.05, y + half), color=SEAT, width=1.6)
        if kind == "in":
            hexane(c, wall - 1.6, y, s)
            way(c, (8.2, y), (9.6, y), color=SEAT, width=2.2)
        else:
            bunch(c, 2.6, y, s)
            way(c, (4.15, y), (4.75, y), color=PUSH, width=2.2)
    words(c, 0.3, 8.5, "\\textbf{hexane}: a chain", pos="right")
    words(c, 0.3, 8.0, "0.43 nm thick", pos="right")
    words(c, 0.3, 5.0, "\\textbf{2,2-dimethylbutane}: a bunch", pos="right")
    words(c, 0.3, 4.5, "0.62 nm thick", pos="right")
    words(c, 7.9, 2.38, "the door: 0.5 nm", pos="right", color=SEAT)
    words(c, 9.8, 6.6, "goes in", pos="right", color=SEAT)
    words(c, 1.6, 0.45, "stays outside", pos="right", color=PUSH)
    c.segment((8.6, 0.6), (12.6, 0.6), color=INK, width=1.8)
    words(c, 10.6, 0.95, "1 nm")
    words(c, 9.6, 4.45, "in the crystal", color=GREY, pos="right")


@figure("p8-07-three-views-hole", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Left a brown brick. Middle one hole, cut along its length, half full of liquid with a hollow face. Right a curve with one step.")
def views(c):
    """P8, Chapter 7, fig:por-three-views."""
    page(c, FULL, 2.6)
    top = [(0.5, 3.9), (3.3, 3.9), (3.9, 4.6), (1.1, 4.6)]
    c.polygon(top, fill=tint(BRICK, 0.4), color=INK, width=1.0)
    c.polygon([(3.3, 2.0), (3.9, 2.7), (3.9, 4.6), (3.3, 3.9)], fill=tint(BRICK, 0.0), color=INK, width=1.0)
    c.polygon([(0.5, 2.0), (3.3, 2.0), (3.3, 3.9), (0.5, 3.9)], fill=tint(BRICK, 0.2), color=INK, width=1.0)
    words(c, 2.2, 0.9, "a brick")
    tube(c, 5.0, 9.0, 3.3, 0.85, coat=0.16, fill=(5.0, 7.0), faces=(False, True))
    words(c, 5.9, 3.3, "liquid")
    words(c, 8.25, 3.3, "vapour")
    words(c, 7.0, 0.9, "one hole in it")
    x = np.linspace(0, 1, 200)
    c.path([(10.1 + 3.2 * u, 1.9 + 0.55 * u**0.3 + 0.5 * u + 1.7 / (1 + math.exp(-(u - 0.6) / 0.03))) for u in x], color=SEAT, width=2.0)
    c.segment((10.1, 1.9), (13.4, 1.9), color=INK, width=0.8)
    c.segment((10.1, 1.9), (10.1, 5.0), color=INK, width=0.8)
    words(c, 11.75, 1.55, "pressure")
    words(c, 10.0, 5.4, "uptake", pos="right")
    words(c, 11.75, 0.9, "all of them together")


def grain(c, x, y, r, holes):
    spot(c, x, y, r, fill=STONE)
    if holes:
        n = int(r / 0.17)
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                u, v = 0.2 * i + (0.1 if j % 2 else 0), 0.19 * j
                if math.hypot(u, v) < r - 0.13:
                    c.circle((x + u, y + v), 0.055, color=None, fill="white")


@figure("p8-07-inside-and-between", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left four large grey grains full of small white holes. Right many small full grains in a heap, with the room between them.")
def between(c):
    """P8, Chapter 7, fig:por-inside-and-between."""
    page(c, FULL, 2.6)
    for x, y in ((1.7, 2.3), (4.2, 2.3), (2.95, 4.45), (5.4, 4.45)):
        grain(c, x, y, 1.22, True)
    for j in range(6):
        for i in range(7):
            x, y = 7.8 + 0.78 * i + (0.39 if j % 2 else 0), 1.5 + 0.7 * j
            spot(c, x, y, 0.39, fill=STONE, width=0.9)
    words(c, 3.5, 0.5, "holes in the grains")
    words(c, 10.3, 0.5, "gaps between full grains")


@figure("p8-07-micropore-fills-at-once", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Left a molecule on an open wall with three blue arrows down to the wall. Right a molecule between two walls with six blue arrows, three up and three down.")
def micro(c):
    """P8, Chapter 7, fig:por-micropore."""
    page(c, FULL, 2.3)

    def wall(x0, y, n, up):
        for k in range(n):
            for j in range(2):
                spot(c, x0 + 0.62 * k + 0.31 * j, y + (-0.54 if up else 0.54) * j, 0.31, fill=STONE, width=0.8)

    for x0, both in ((1.0, False), (8.0, True)):
        wall(x0, 1.6, 7, True)
        m, y = x0 + 1.86, 2.48
        if both:
            wall(x0, 3.36, 7, False)
        for s in ((-1, 1) if both else (-1,)):
            for dx in (-0.62, 0, 0.62):
                n = math.hypot(dx, 0.75)
                way(c, (m + 0.36 * dx / n, y + s * 0.36 * 0.75 / n), (m + 0.9 * dx, y + s * 0.62), color=PULL, width=1.6)
        ball(c, m, y, 0.33)
    ball(c, 3.9, 4.6, 0.33, sits=False)
    words(c, 2.9, 0.45, "open wall: one side pulls")
    words(c, 9.9, 0.45, "narrow hole: both sides pull")


@figure("p8-07-hollow-face", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A hole cut along its length. Its left half is full of liquid and ends in a hollow face. A thin layer covers the wall on the right. The width d, the layer t and the radius r are marked.")
def hollow(c):
    """P8, Chapter 7, fig:por-hollow-face."""
    page(c, FULL, 2.7)
    y, h, t = 3.4, 1.8, 0.5
    tube(c, 0.4, 10.4, y, h, coat=t, fill=(0.4, 4.6), faces=(False, True), wall=0.7)
    r = h - t
    m = 4.6 + r
    c.point((m, y), color=INK, r=2.2)
    a = math.radians(145)
    c.segment((m, y), (m + r * math.cos(a), y + r * math.sin(a)), color=INK, width=1.4)
    words(c, m - 0.35, y + 0.62, "$r$")
    c.arrow((8.4, y - h), (8.4, y + h), color=PRICE, width=1.3, both=True)
    words(c, 8.6, y, "$d$", pos="right", color=PRICE)
    words(c, 9.7, y + h - t / 2, "layer, $t$", color=INK)
    words(c, 2.4, y, "liquid")
    words(c, 6.9, y - 0.75, "vapour")
    lines(c, 10.8, 4.6, ["the hollow face:", "half of a ball", "", "$r = d/2 - t$"])
    words(c, 2.4, y + h + 0.35, "wall")


@figure("p8-07-fills-in-steps", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Four pictures of one hole of 10 nanometres. At a relative pressure of 0.3 a thin coat, at 0.7 a thicker one, at 0.87 a coat that is still open, at 0.90 a full hole.")
def fills(c):
    """P8, Chapter 7, fig:por-fills. The hole of 10 nm is 3 cm wide; the coats are those of the text."""
    page(c, FULL, 2.9)
    up = pressure(10, 2)
    assert 0.88 < up < 0.89
    for k, x in enumerate((0.30, 0.70, 0.87, 0.90)):
        x0, t = 0.35 + 3.4 * k, float(coat(x)) * 0.3
        tube(c, x0, x0 + 2.8, 3.9, 1.5, coat=t, fill=(x0, x0 + 2.8) if x > up else None, wall=0.5)
        words(c, x0 + 1.4, 1.35, f"$x$ = {x:.2f}")
        words(c, x0 + 1.4, 0.8, "full" if x > up else f"coat {float(coat(x)):.1f} nm", color=GREY)
        if x < up:
            words(c, x0 + 1.4, 3.9, "vapour", color=GREY)
        else:
            words(c, x0 + 1.4, 3.9, "liquid")
        if k:
            way(c, (x0 - 0.5, 3.9), (x0 - 0.1, 3.9), width=1.5)
    words(c, 6.9, 6.6, "the same hole, 10 nm wide, on the way up")


@figure("p8-07-check-damp-room", size=(FULL * 0.95, 2.2), aspect="auto", kind="drawing",
        alt="Three bricks A, B and C in a room with 85 percent humidity. Their holes are 5 nanometres, 12 nanometres and 1 micrometre wide.")
def bricks(c):
    """P8, Chapter 7, fig:por-check-bricks."""
    page(c, FULL * 0.95, 2.2)
    card(c, 0.3, 0.9, 12.8, 5.2, color=GREY, fill=tint(WATER, 0.93))
    words(c, 6.5, 4.75, "air in the room: humidity 85 percent", color=PULL)
    for x, name, d in ((1.2, "A", "5 nm"), (5.0, "B", "12 nm"), (8.8, "C", "1 µm")):
        c.polygon([(x, 1.5), (x + 2.6, 1.5), (x + 2.6, 3.0), (x, 3.0)], fill=tint(BRICK, 0.2), color=INK, width=1.0)
        c.polygon([(x, 3.0), (x + 2.6, 3.0), (x + 3.1, 3.55), (x + 0.5, 3.55)], fill=tint(BRICK, 0.45), color=INK, width=1.0)
        c.polygon([(x + 2.6, 1.5), (x + 3.1, 2.05), (x + 3.1, 3.55), (x + 2.6, 3.0)], fill=tint(BRICK, 0.0), color=INK, width=1.0)
        words(c, x + 1.3, 2.25, "\\textbf{" + name + "}")
        words(c, x + 1.4, 0.45, f"holes of {d}")


@figure("p8-07-two-faces-up-and-down", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Above, a hole with a coat on its wall; beside it its cross section, a ring with one curve. Below, the full hole with a hollow face at each end like the inside of a ball.")
def faces(c):
    """P8, Chapter 7, fig:por-two-faces."""
    page(c, FULL, 3.4)
    y1, y2, h, t = 6.55, 2.6, 1.1, 0.25
    tube(c, 0.4, 7.0, y1, h, coat=t, wall=0.4)
    tube(c, 0.4, 7.0, y2, h, coat=t, fill=(1.6, 5.8), faces=(True, True), wall=0.4)
    words(c, 3.7, y1, "vapour", color=GREY)
    words(c, 3.7, y2, "liquid")
    for y in (y1,):
        spot(c, 8.9, y, h + 0.35, fill=STONE, edge=None)
        spot(c, 8.9, y, h, fill=tint(WATER, 0.6), edge=INK)
        spot(c, 8.9, y, h - t, fill="white", edge=WATER, width=1.6)
        c.segment((8.9, y), (8.9 + (h - t) * math.cos(0.8), y + (h - t) * math.sin(0.8)), color=INK, width=1.2)
        words(c, 9.0, y + 0.42, "$r$", pos="left")
    lines(c, 10.8, y1 + 0.75, ["\\textbf{Way up.} Curved", "around, straight", "along: one curve.", "Pull $\\gamma/r$"], step=0.5)
    r = h - t
    m, yy = 9.3, y2
    c.path(ring(m, yy, r, math.pi / 2, 3 * math.pi / 2), color=WATER, width=2.2)
    c.path([(m + 0.28 * math.cos(u), yy + r * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 60)], color=WATER, width=1.4)
    c.segment((m, yy), (m + r * math.cos(2.5), yy + r * math.sin(2.5)), color=INK, width=1.2)
    words(c, m - 0.5, yy - 0.12, "$r$")
    lines(c, 10.8, y2 + 0.75, ["\\textbf{Way down.}", "Curved in both", "directions: a ball.", "Pull $2\\gamma/r$"], step=0.5)
    words(c, 3.7, 4.55, "from the side", color=GREY)
    words(c, 8.9, 4.55, "one face", color=GREY)


def cave(c, x, y, state, k=1.0, liquid=WATER, neck=0.35, wide=1.05, shade=0.6):
    """A cave with a neck to the right in a block of stone. state is (coat, neck full, cave full)."""
    coat, neck_full, full = state
    x0, x1 = x, x + 3.7 * k
    block(c, x0, y - 1.45 * k, x1, y + 1.45 * k, fill=STONE)
    m, w, n = x + 1.35 * k, wide * k, neck * k
    a = math.asin(n / w)

    def room(g):
        """The outline of cave and neck, g inside the walls."""
        w2, n2 = w - g, n - g
        b = math.asin(n2 / w2)
        return [*ring(m, y, w2, b, 2 * math.pi - b), (x1, y - n2), (x1, y + n2)]

    c.polygon(room(0), fill=tint(liquid, shade) if coat or full else "white", color=None)
    if full:
        c.path([(x1, y + n), *ring(m, y, w, a, 2 * math.pi - a), (x1, y - n)], color=INK, width=1.1)
        return m, x1
    if coat:
        inner = room(coat)
        if neck_full:
            c.circle((m, y), w - coat, color=liquid, fill="white", width=1.2)
        else:
            c.polygon(inner, fill="white", color=None)
            c.path([(x1, y + n - coat), *inner[:-2], (x1, y - n + coat)], color=liquid, width=1.2)
    c.path([(x1, y + n), *ring(m, y, w, a, 2 * math.pi - a), (x1, y - n)], color=INK, width=1.1)
    return m, x1


@figure("p8-07-neck-and-cave", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Two rows of a cave with a neck to the outside. Way up: only a coat, then the neck full, then all full. Way down: all full, still full, then both empty at once.")
def neck(c):
    """P8, Chapter 7, fig:por-neck."""
    page(c, FULL, 3.6)
    g = 0.14
    up, down = [(g, False, False), (g, True, False), (0, True, True)], [(0, True, True), (0, True, True), (g, False, False)]
    for y, row, name, say in ((6.4, up, "Way up", ("a coat", "the neck is full", "the cave is full too")),
                              (2.2, down, "Way down", ("all is full", "the cave would like to go", "the neck lets go: all empty"))):
        words(c, 0.2, y + 1.85, "\\textbf{" + name + "}", pos="right")
        for k, state in enumerate(row):
            x = 0.4 + 4.55 * k
            cave(c, x, y, state)
            words(c, x + 1.85, y - 1.8, say[k])
            if k:
                way(c, (x - 0.7, y), (x - 0.12, y), color=PRICE, width=1.8)


@figure("p8-07-does-not-wet", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Mercury stands above a solid with three holes. It has gone into the wide one. At the two narrow ones it only bulges into the opening.")
def not_wet(c):
    """P8, Chapter 7, fig:por-does-not-wet."""
    page(c, FULL, 2.5)
    y, x0, x1 = 3.4, 0.5, 9.6
    holes = ((2.2, 0.8), (5.4, 0.32), (7.9, 0.14))
    c.polygon([(x0, y), (x1, y), (x1, y + 1.8), (x0, y + 1.8)], fill=tint(METAL, 0.25), color=None)
    edge = x0
    for m, h in holes:
        block(c, edge, 0.6, m - h, y, fill=STONE)
        edge = m + h
    block(c, edge, 0.6, x1, y, fill=STONE)
    a = math.radians(140)
    for m, h in holes:
        r = h / abs(math.cos(a))
        half = math.asin(h / r)
        deep = 2.0 if h == 0.8 else 0.0
        mid = y - deep + r * math.cos(half)
        cap = [(m + r * math.sin(u), mid - r * math.cos(u)) for u in np.linspace(-half, half, 30)]
        c.polygon([(m - h, y + 0.02), *cap, (m + h, y + 0.02)], fill=tint(METAL, 0.25), color=None)
        c.path(cap, color=INK, width=1.5)
    words(c, 5.0, y + 0.95, "mercury at one pressure")
    for x in (2.2, 5.4, 7.9):
        way(c, (x, y + 2.7), (x, y + 1.95), color=PUSH, width=2.0)
    words(c, 8.4, y + 2.35, "push", color=PUSH, pos="right")
    lines(c, 10.0, 4.6, ["Wide door: in.", "", "Narrow doors:", "it bulges and", "waits outside."])


@figure("p8-07-ink-bottle", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A wide cave behind a narrow neck, full of mercury. The neck is marked as what the pressure sees, the cave as what the volume sees. Beside it a small list with one bar at the width of the neck.")
def ink_bottle(c):
    """P8, Chapter 7, fig:por-ink-bottle."""
    page(c, FULL, 2.5)
    y = 3.3
    m, x1 = cave(c, 0.5, y, (0, True, True), k=1.45, liquid=METAL, shade=0.25)
    c.polygon([(x1, y - 2.1), (x1 + 0.7, y - 2.1), (x1 + 0.7, y + 2.1), (x1, y + 2.1)], fill=tint(METAL, 0.25), color=None, layer=FILL)
    c.arrow((x1 - 0.7, y - 0.51), (x1 - 0.7, y + 0.51), color=PUSH, width=1.4, both=True)
    words(c, x1 - 1.0, y + 1.0, "14 nm", color=PUSH)
    c.arrow((m - 1.5, y), (m + 1.5, y), color=SEAT, width=1.4, both=True)
    words(c, m, y + 0.35, "1 µm", color=SEAT)
    words(c, x1 + 0.35, 0.75, "mercury")
    x0 = 8.3
    c.segment((x0, 1.6), (13.2, 1.6), color=INK, width=0.9)
    c.segment((x0, 1.6), (x0, 5.3), color=INK, width=0.9)
    block(c, x0 + 0.9, 1.6, x0 + 1.4, 4.6, fill=tint(PUSH, 0.4), edge=PUSH)
    c.polygon([(x0 + 3.5, 1.6), (x0 + 4.0, 1.6), (x0 + 4.0, 4.6), (x0 + 3.5, 4.6)], fill=None, color=SEAT, width=1.3, dash="dashed")
    words(c, x0 + 1.15, 1.25, "14 nm")
    words(c, x0 + 3.75, 1.25, "1 µm")
    words(c, x0 + 1.15, 4.95, "it writes here", color=PUSH)
    words(c, x0 + 3.75, 4.95, "it is there", color=SEAT)
    words(c, x0 + 2.4, 0.65, "width in the list")
    words(c, x0 - 0.1, 5.75, "volume", pos="right")


@figure("p8-07-drying-beads", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three pictures of the same piece of a bead with narrow holes on the left and a wide gap on the right. First dry, then with a coat of water, then with the narrow holes full and the gap still open.")
def beads(c):
    """P8, Chapter 7, fig:por-beads."""
    page(c, FULL, 2.7)
    rng = random.Random(5)
    for k, name in enumerate(("fresh from the factory", "first a coat", "the narrow holes are full")):
        x = 0.4 + 4.5 * k
        block(c, x, 1.2, x + 4.0, 4.9, fill=STONE)
        for m, h in ((0.6, 0.15), (1.3, 0.15), (2.0, 0.15), (3.1, 0.55)):
            full = k == 2 and h < 0.2
            c.polygon([(x + m - h, 1.7), (x + m + h, 1.7), (x + m + h, 4.9), (x + m - h, 4.9)], fill=tint(WATER, 0.4) if k else "white", color=None)
            if not full and k:
                g = 0.06 if h < 0.2 else 0.08
                c.polygon([(x + m - h + g, 1.7 + g), (x + m + h - g, 1.7 + g), (x + m + h - g, 4.9), (x + m - h + g, 4.9)], fill="white", color=None)
            c.path([(x + m - h, 4.9), (x + m - h, 1.7), (x + m + h, 1.7), (x + m + h, 4.9)], color=INK, width=1.0)
        for _ in range((13, 8, 5)[k]):
            c.circle((x + rng.uniform(0.1, 3.9), rng.uniform(5.25, 6.35)), 0.07, color=WATER, fill=tint(WATER, 0.3), width=0.6)
        words(c, x + 2.0, 0.65, name)


@figure("p8-07-brick-in-rain", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three pictures of one corner of a brick with a wide, a middle and a fine hole. In the rain the wide hole is nearly full and the others only a little. After an hour the wide one is empty and the others are full. "
            "In damp air only the finest is wet.")
def rain(c):
    """P8, Chapter 7, fig:por-brick."""
    page(c, FULL, 2.7)
    holes = ((4.75, 0.42), (3.45, 0.18), (2.35, 0.07))
    levels = ((3.1, 1.0, 0.35), (0.0, 3.5, 3.5), (0.0, 0.0, 3.5))
    for k, name in enumerate(("in the rain", "an hour later", "damp air, days later")):
        x = 0.6 + 4.55 * k
        block(c, x, 1.6, x + 3.7, 5.6, fill=tint(BRICK, 0.45))
        c.polygon([(x + 3.36, 2.35), (x + 3.5, 2.35), (x + 3.5, 5.17), (x + 3.36, 5.17)], fill=tint(BRICK, 0.1), color=None)
        for (y, h), wet in zip(holes, levels[k], strict=True):
            c.polygon([(x, y - h), (x + 3.5, y - h), (x + 3.5, y + h), (x, y + h)], fill="white", color=None)
            if wet:
                c.polygon([(x, y - h), (x + wet, y - h), (x + wet, y + h), (x, y + h)], fill=tint(WATER, 0.3), color=None)
            c.path([(x, y + h), (x + 3.5, y + h), (x + 3.5, y - h), (x, y - h)], color=INK, width=1.0)
        if k == 0:
            for j in range(9):
                yy = 1.9 + 0.45 * j
                c.segment((x - 0.42, yy + 0.22), (x - 0.12, yy), color=WATER, width=1.6)
        words(c, x + 1.85, 1.1, name)
    words(c, 6.9, 0.45, "three holes, from wide to fine, open to the left and joined inside", color=GREY)


@figure("p8-07-stone-and-ice", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="The same stone at minus 1, minus 5, minus 10 and minus 20 degrees. It has four holes of 50, 15, 8 and 3 nanometres. Water is liquid in all of them at minus 1, then ice comes in the widest first.")
def stone(c):
    """P8, Chapter 7, fig:por-stone."""
    page(c, FULL, 2.8)
    holes = ((5.15, 50, 0.52), (3.95, 15, 0.29), (3.0, 8, 0.18), (2.3, 3, 0.08))
    for k, (temp, limit) in enumerate((("$-1$ °C", 105), ("$-5$ °C", 22), ("$-10$ °C", 12), ("$-20$ °C", 6.4))):
        x = 1.6 + 3.05 * k
        shift = 51.9 / {0: 1, 1: 5, 2: 10, 3: 20}[k]
        assert abs(2 * (shift + 0.6) / limit - 1) < 0.04
        block(c, x, 1.8, x + 2.7, 6.0, fill=STONE)
        for y, d, h in holes:
            ice = d > limit
            c.polygon([(x + 0.25, y - h), (x + 2.45, y - h), (x + 2.45, y + h), (x + 0.25, y + h)], fill="white" if ice else tint(WATER, 0.35), color=INK, width=1.0)
            if ice:
                n = 7
                for j in range(n):
                    u = x + 0.3 + 2.1 * j / n
                    c.segment((u, y - h), (u + 0.3, y + h), color=PULL, width=0.8)
        words(c, x + 1.35, 1.35, temp)
        words(c, x + 1.35, 0.85, f"liquid below {limit:g} nm", color=GREY, size="footnotesize")
    for y, d, _ in holes:
        words(c, 1.4, y, f"{d} nm", pos="left")
    words(c, 6.9, 0.3, "blue: water, with lines: ice (the widths are not to scale)", color=GREY)


@figure("p8-07-sieve-for-molecules", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Five circles on one scale: water 0.265, nitrogen 0.364, methane 0.38, hexane 0.43 and 2,2-dimethylbutane 0.62 nanometres. A green bar across all of them shows the door of 0.5 nanometres. Only the last one is wider.")
def sieve(c):
    """P8, Chapter 7, fig:por-sieve. 1 nm is 4.6 cm on the page."""
    page(c, FULL, 2.6)
    s, y = 4.6, 3.6
    for x, d, name in ((1.2, 0.265, "water"), (3.5, 0.364, "nitrogen"), (5.9, 0.38, "methane"), (8.4, 0.43, "hexane"), (11.6, 0.62, "2,2-dimethylbutane")):
        out = d > 0.5
        spot(c, x, y, d * s / 2, fill=tint(PUSH if out else GREY, 0.55), edge=PUSH if out else INK, width=1.3)
        words(c, x, y, f"{d:g}")
        words(c, x, 1.35, name)
        words(c, x, 0.8, "stays outside" if out else "goes in", color=PUSH if out else SEAT)
    for q in (1, -1):
        c.segment((0.2, y + q * 0.25 * s), (13.3, y + q * 0.25 * s), color=SEAT, width=1.6)
    words(c, 0.2, y + 0.25 * s + 0.35, "the door of zeolite 5A, 0.5 nm; all widths in nm", pos="right", color=SEAT)


@figure("p8-07-lab-towel", size=(FULL, 2.6), aspect="auto", kind="apparatus",
        alt="A table from the side. Left a tray with a dish of water, wet paper that hangs over it from a hand, and a cup. Right, apart from it, a pocket scale with a dry cup, and two pairs of glasses.")
def lab(c):
    """P8, Chapter 7, fig:por-lab."""
    page(c, FULL, 2.6)
    c.segment((0.2, 1.1), (13.6, 1.1), color=INK, width=1.6)
    c.path([(0.6, 1.75), (0.7, 1.2), (7.6, 1.2), (7.7, 1.75)], color=INK, width=1.6)
    words(c, 4.1, 0.65, "tray with an edge")
    c.polygon([(1.2, 1.3), (5.0, 1.3), (5.15, 1.85), (1.05, 1.85)], fill=tint(WATER, 0.6), color=None)
    c.path([(1.0, 2.2), (1.2, 1.28), (5.0, 1.28), (5.2, 2.2)], color=INK, width=1.4)
    words(c, 2.0, 1.58, "water", color=PULL)
    c.polygon([(2.9, 5.0), (4.3, 4.45), (3.9, 2.75), (3.0, 3.05)], fill="#F5F0E6", color=INK, width=1.1)
    c.path([(3.0, 3.6), (3.6, 3.5), (4.0, 3.7)], color=GREY, width=0.7)
    c.rounded_rect(1.2, 5.0, 2.7, 5.75, 0.2, color=INK, width=1.0, fill="#E8C4A0")
    c.rounded_rect(2.3, 5.1, 3.35, 5.36, 0.12, color=INK, width=1.0, fill="#E8C4A0")
    c.rounded_rect(2.3, 4.78, 3.25, 5.04, 0.12, color=INK, width=1.0, fill="#E8C4A0")
    c.rounded_rect(0.4, 4.85, 1.5, 5.9, 0.15, color=INK, width=1.0, fill=tint(PULL, 0.6))
    for x, y in ((3.7, 2.55), (3.7, 2.25)):
        c.circle((x, y), 0.07, color=WATER, fill=tint(WATER, 0.3), width=0.7)
    words(c, 4.6, 4.9, "hang one minute", pos="right")
    c.path([(5.9, 2.75), (6.05, 1.28), (7.0, 1.28), (7.15, 2.75)], color=INK, width=1.4)
    words(c, 6.5, 3.1, "cup")
    c.rounded_rect(9.4, 1.15, 12.2, 1.75, 0.1, color=INK, width=1.3, fill="#E5E7EB")
    words(c, 10.8, 1.43, "12.4 g", size="footnotesize")
    c.segment((9.7, 1.84), (11.9, 1.84), color=INK, width=2.0)
    c.path([(10.1, 3.3), (10.3, 1.95), (11.3, 1.95), (11.5, 3.3)], color=INK, width=1.4)
    c.polygon([(10.4, 2.0), (11.2, 2.0), (11.25, 2.35), (10.35, 2.4)], fill="#F5F0E6", color=INK, width=0.8)
    words(c, 10.9, 0.65, "scale, at the dry end")
    for x in (9.5, 11.8):
        for q in (0, 0.62):
            c.rounded_rect(x + q, 4.55, x + q + 0.5, 4.95, 0.12, color=INK, width=1.3, fill=tint(WATER, 0.88))
        c.segment((x + 0.5, 4.8), (x + 0.62, 4.8), color=INK, width=1.3)
    words(c, 11.2, 5.4, "glasses for both")


@figure("p8-07-error-hole-is-a-bucket", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Above, a bucket at three levels with an arrow that goes both ways. Below, a hole: with a coat, full, and with two hollow faces that draw back, joined by arrows that go one way only.")
def bucket(c):
    """P8, Chapter 7, fig:por-error-bucket."""
    page(c, FULL, 3.0)
    for k, level in enumerate((0.25, 0.75, 1.3)):
        x = 3.3 + 3.9 * k
        a = 0.12 * level
        c.polygon([(x - 0.75, 5.3), (x + 0.75, 5.3), (x + 0.75 + a, 5.3 + level), (x - 0.75 - a, 5.3 + level)], fill=tint(WATER, 0.5), color=None)
        c.path([(x - 0.95, 7.0), (x - 0.75, 5.3), (x + 0.75, 5.3), (x + 0.95, 7.0)], color=INK, width=1.6)
        if k:
            c.arrow((x - 2.6, 6.1), (x - 1.3, 6.1), color=PRICE, width=1.8, both=True)
    words(c, 0.2, 6.1, "a bucket", pos="right")
    words(c, 0.2, 2.75, "a hole", pos="right")
    y, h, t = 2.75, 0.75, 0.16
    for k in range(3):
        x = 2.0 + 3.9 * k
        tube(c, x, x + 2.6, y, h, coat=t, fill=None if k == 0 else ((x, x + 2.6) if k == 1 else (x + 0.85, x + 1.75)), faces=(k == 2, k == 2), wall=0.3)
        if k:
            way(c, (x - 1.15, y), (x - 0.15, y), color=PRICE, width=1.8)
    words(c, 3.3, 1.35, "a coat")
    words(c, 7.2, 1.35, "full, at $x_\\mathrm{up}$")
    words(c, 11.1, 1.35, "ends draw back, at $x_\\mathrm{down}$")


@figure("p8-07-summary-holes", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Four cards. First a line of widths with borders at 2 and 50 nanometres. Second a hole with a hollow face. Third a cave behind a full neck. Fourth mercury before a door.")
def summary(c):
    """P8, Chapter 7, fig:por-summary."""
    page(c, FULL, 3.6)
    spots = ((0.2, 4.75, "1. How wide?"), (6.9, 4.75, "2. When does it fill?"), (0.2, 0.35, "3. When does it empty?"), (6.9, 0.35, "4. What does a push tell?"))
    for x, y, name in spots:
        card(c, x, y, x + 6.4, y + 4.1)
        words(c, x + 0.25, y + 3.65, "\\textbf{" + name + "}", pos="right")
    x, y = 0.2, 4.75
    c.segment((x + 0.4, y + 1.7), (x + 6.0, y + 1.7), color=INK, width=1.4)
    for u, name in ((2.2, "2 nm"), (4.2, "50 nm")):
        c.segment((x + u, y + 1.45), (x + u, y + 1.95), color=INK, width=1.4)
        words(c, x + u, y + 1.1, name)
    for u, name in ((1.25, "micro"), (3.2, "meso"), (5.2, "macro")):
        words(c, x + u, y + 2.35, name, color=SEAT)
    words(c, x + 3.2, y + 0.45, "a class for each way of filling")
    x, y = 6.9, 4.75
    tube(c, x + 0.4, x + 6.0, y + 2.2, 0.7, coat=0.14, fill=(x + 0.4, x + 3.0), faces=(False, True), wall=0.25)
    words(c, x + 3.2, y + 0.55, "$\\ln x = -l_\\mathrm{K}/r$, before the air is full")
    x, y = 0.2, 0.35
    cave(c, x + 0.4, y + 2.1, (0, True, True), k=0.8)
    lines(c, x + 3.7, y + 2.75, ["the neck", "holds the cave,", "and the faces", "are not the same"], step=0.48)
    words(c, x + 3.2, y + 0.45, "later than it filled")
    x, y = 6.9, 0.35
    m, x1 = cave(c, x + 0.4, y + 2.1, (0, False, False), k=0.8)
    c.polygon([(x1, y + 0.94), (x1 + 0.8, y + 0.94), (x1 + 0.8, y + 3.26), (x1, y + 3.26)], fill=tint(METAL, 0.25), color=None, layer=FILL)
    cap = [(x1 + 0.02 - 0.2 * math.cos(u), y + 2.1 + 0.28 * math.sin(u)) for u in np.linspace(-math.pi / 2, math.pi / 2, 20)]
    c.polygon(cap, fill=tint(METAL, 0.25), color=None)
    c.path(cap, color=INK, width=1.2)
    way(c, (x1 + 1.45, y + 2.1), (x1 + 0.88, y + 2.1), color=PUSH, width=2.0)
    words(c, x1 + 1.52, y + 2.1, "mercury", pos="right", color=PUSH)
    words(c, x + 3.2, y + 0.45, "the door, not the room")


@figure("p8-07-problem-three-balls", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three equal balls that touch each other, seen from above, with a small circle that just fits between them. A triangle joins the three middles. The width D of a ball is marked.")
def three_balls(c):
    """P8, Chapter 7, fig:por-problem-balls."""
    page(c, FULL, 2.6)
    r = 1.45
    pts = [(4.3 - r, 1.75), (4.3 + r, 1.75), (4.3, 1.75 + r * math.sqrt(3))]
    for x, y in pts:
        spot(c, x, y, r, fill=tint(STONE, 0.2))
    c.polygon(pts, fill=None, color=PULL, width=1.2, dash="dashed")
    mid = (4.3, 1.75 + r / math.sqrt(3))
    spot(c, *mid, r * (2 / math.sqrt(3) - 1), fill=tint(SEAT, 0.3), edge=SEAT, width=1.3)
    c.arrow((4.3 - r, pts[2][1]), (4.3 + r, pts[2][1]), color=INK, width=1.2, both=True)
    words(c, 4.3, pts[2][1] + 0.35, "$D$")
    c.segment((4.55, mid[1]), (8.0, 3.4), color=GREY, width=0.8)
    lines(c, 8.1, 3.4, ["the widest rod that", "goes through the door"], color=SEAT)
    lines(c, 8.1, 2.2, ["dashed: the triangle", "of the three middles"], color=PULL)


@figure("p8-07-problem-slit", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left a slit between two flat plates with a coat on each. Right a tube of the same width with a coat all around, seen from its end.")
def slit(c):
    """P8, Chapter 7, fig:por-problem-slit."""
    page(c, FULL, 2.6)
    w, t, deep = 1.1, 0.22, 0.9
    x0, x1, y = 0.6, 5.6, 2.9
    for s in (1, -1):
        block(c, x0, y + s * w if s > 0 else y - w - 0.6, x1, y + w + 0.6 if s > 0 else y - w, fill=STONE)
        c.polygon([(x0, y + s * w), (x1, y + s * w), (x1, y + s * (w - t)), (x0, y + s * (w - t))], fill=tint(WATER, 0.5), color=None)
        c.segment((x0, y + s * (w - t)), (x1, y + s * (w - t)), color=WATER, width=1.4)
    for s in (1,):
        c.polygon([(x0, y + w + 0.6), (x1, y + w + 0.6), (x1 + deep, y + w + 1.1), (x0 + deep, y + w + 1.1)], fill=tint(STONE, 0.4), color=INK, width=1.0)
    c.arrow((3.1, y - w + t), (3.1, y + w - t), color=PRICE, width=1.4, both=True)
    words(c, 3.3, y, "$w$", pos="right", color=PRICE)
    words(c, 3.1, 0.6, "a slit: two flat coats")
    m = 9.6
    spot(c, m, y, w + 0.6, fill=STONE)
    spot(c, m, y, w, fill=tint(WATER, 0.5))
    spot(c, m, y, w - t, fill="white", edge=WATER, width=1.4)
    c.arrow((m - w + t, y), (m + w - t, y), color=PRICE, width=1.4, both=True)
    words(c, m, y + 0.3, "$w$", color=PRICE)
    words(c, m, 0.6, "a tube: the coat goes round")


@figure("p8-07-problem-thread", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three pictures of a cave of 1 micrometre behind a neck of 14 nanometres. First both are full of mercury, then the neck is empty and the cave full, then a last picture with a question mark.")
def thread(c):
    """P8, Chapter 7, fig:por-problem-thread."""
    page(c, FULL, 2.6)
    y = 3.4
    for k, say in enumerate(("200 MPa", "50 MPa", "0.1 MPa")):
        x = 0.4 + 4.55 * k
        m, x1 = cave(c, x, y, (0, True, True) if k == 0 else (0, False, False), liquid=METAL, shade=0.25, neck=0.16)
        if k:
            c.circle((m, y), 1.02, color=INK, fill=tint(METAL, 0.25), width=1.0)
        if k == 2:
            words(c, m, y, "?")
        words(c, x + 1.85, 1.4, say)
        if k:
            way(c, (x - 0.7, y), (x - 0.12, y), color=PRICE, width=1.8)
    words(c, 6.9, 0.6, "neck 14 nm, cave 1 µm, not to scale", color=GREY)


COLOURS = "real"
