"""E2, Chapter 2: the soil from near, the plate of clay, the four ends of a molecule, and the table of the lab."""

from _e2_02 import (
    AIR,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SKY,
    STUFF,
    WATER,
    WET,
    card,
    dots,
    drop,
    figure,
    lines,
    math,
    np,
    page,
    room,
    sun,
    tint,
    words,
)

HUMUS = "#6B3E12"
SAND = "#EADBC0"


def grain(c, x, y, r, seed, film=0.2, skin=0.1):
    """A grain of sand with a brown skin and a film of water."""
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2 * math.pi, 73)[:-1]
    w = sum(rng.uniform(-0.06, 0.06) * np.cos(k * a + rng.uniform(0, 6)) for k in (2, 3, 4, 5))
    ring = lambda d: [(x + (r * (1 + v) + d) * math.cos(t), y + (r * (1 + v) + d) * math.sin(t)) for v, t in zip(w, a, strict=True)]
    return ring(film + skin), ring(skin), ring(0)


@figure("e2-02-soil-grain", size=(FULL, 3.2), kind="drawing",
        alt="Soil from near. Large pale grains of sand, each with a thin brown skin and a blue film of water around it. Between two grains a stack of thin grey plates, the clay. The gaps between the grains are full of air. Three red dots: one in a brown skin, one in the water, one in the air.")
def soil(c):
    page(c, FULL, 3.2)
    x0, x1, y0, y1 = 0.3, 9.3, 0.3, 7.8
    room(c, x0, y0, x1, y1, SKY, None)
    grains = [grain(c, *g) for g in ((2.2, 6.05, 1.25, 1), (5.35, 6.1, 1.35, 2), (7.9, 5.05, 1.05, 3), (1.75, 2.8, 1.15, 4), (4.6, 2.65, 1.3, 5), (7.65, 1.95, 1.2, 6))]
    for k, (fill, edge, wide) in enumerate(((WET, WATER, 0.7), (tint(HUMUS, 0.25), HUMUS, 0.6), (SAND, "#A8906A", 0.6))):
        for g in grains:
            c.polygon(g[k], fill=fill, color=edge, width=wide)
    for k in range(6):
        a, b = 2.9 + 0.05 * k, 4.05 + 0.13 * k
        c.polygon([(a, b), (a + 1.15, b + 0.22), (a + 1.15, b + 0.3), (a, b + 0.08)], fill="#9CA3AF", color="#374151", width=0.5)
    places = {"skin": (5.92, 3.27), "film": (6.42, 2.0), "air": (6.75, 3.75)}
    a, b, _ = grains[4]
    skin = min(range(72), key=lambda i: math.hypot(b[i][0] - 5.8, b[i][1] - 3.5))
    film = min(range(72), key=lambda i: math.hypot(a[i][0] - 6.1, a[i][1] - 2.4))
    inner = lambda ring, i, d: (ring[i][0] + d * (4.6 - ring[i][0]) / 1.5, ring[i][1] + d * (2.65 - ring[i][1]) / 1.5)
    places["skin"], places["film"] = inner(b, skin, 0.05), inner(a, film, 0.1)
    dots(c, places.values(), 2.8)
    for y, (p, said, ink) in zip((7.2, 5.95, 4.6, 3.55, 2.4, 1.2), (((5.9, 6.7), "sand", INK), ((4.0, 4.55), "clay, thin plates", INK), (places["air"], "air in the gaps", AIR),
                                 (places["skin"], "organic matter, brown", HUMUS), (places["film"], "a film of water", WATER), (None, "", INK)), strict=True):
        if p:
            c.segment((9.55, y), (p[0] + 0.1, p[1]), color=GREY, width=0.7)
            words(c, 9.65, y, said, ink, pos="right")
    dots(c, [(9.8, 1.0)], 2.8)
    words(c, 10.0, 1.0, "the molecule", STUFF, pos="right")
    room(c, x0, y0, x1, y1, None)


def badge(c, x, y, sign, r=0.17, ink=INK):
    c.circle((x, y), r, color=ink, fill="white", width=1.0)
    if sign:
        c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=ink, width=1.2)
    if sign == "+":
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color=ink, width=1.2)


def pill(c, x, y, sign, ink):
    c.rounded_rect(x - 0.62, y - 0.24, x + 0.62, y + 0.24, 0.23, color=ink, fill=tint(ink, 0.65), width=1.2)
    if sign:
        badge(c, x - 0.32, y, sign, ink=ink)


@figure("e2-02-charge-changes-all", size=(FULL, 2.8), kind="drawing",
        alt="Below, a grey plate of clay with a row of minus signs. Left a molecule with a plus sits on the plate. In the middle a molecule with a minus turns away from the plate and goes to the right with the water. Right a molecule without a charge goes into a brown lump of organic matter that lies on the plate.")
def charge(c):
    page(c, FULL, 2.8)
    room(c, 0.3, 1.0, 13.16, 6.8, WET, None)
    room(c, 0.3, 0.6, 13.16, 1.55, "#C6CBD2", "#374151")
    for k in range(15):
        badge(c, 0.85 + 0.84 * k, 1.27, "-", 0.16, "#374151")
    words(c, 6.73, 0.25, "a plate of clay", size=FINE)
    c.path([(9.2, 1.55), (9.4, 2.4), (10.0, 3.0), (11.15, 3.2), (12.3, 3.0), (12.85, 2.4), (13.0, 1.55)], closed=True, color=HUMUS, fill=tint(HUMUS, 0.35), width=1.2)
    words(c, 11.15, 2.68, "organic matter", "white", size=FINE)
    pill(c, 2.3, 5.4, "+", "#1D4ED8")
    c.arrow((2.3, 5.05), (2.3, 2.25), color=INK, width=1.4)
    pill(c, 2.3, 1.85, "+", "#1D4ED8")
    words(c, 2.3, 6.2, "a cation: held by the clay", size=FINE)
    pill(c, 5.75, 5.4, "-", STUFF)
    swing = [(5.75 + 2.6 * t, 5.05 - 2.1 * (1 - (2 * t - 1) ** 2)) for t in np.linspace(0, 1, 40)]
    c.path(swing[:-3], color=INK, width=1.4)
    c.arrow(swing[-4], swing[-1], color=INK, width=1.4)
    words(c, 6.9, 6.2, "an anion: turned away", size=FINE)
    pill(c, 11.15, 5.4, "", GREY)
    c.arrow((11.15, 5.05), (11.15, 3.35), color=INK, width=1.4)
    pill(c, 11.15, 2.02, "", GREY)
    words(c, 11.15, 6.2, "no charge: into the brown", size=FINE)


@figure("e2-02-four-ends", size=(FULL, 2.6), kind="drawing",
        alt="Four cards. Light, with a sun: the molecule must take the light in. Water, with a drop: there must be an atom that water can replace. The radical OH, with an O and an H and a dot: there must be a hydrogen atom to take. Living things, with three bacteria: there must be an enzyme that fits, and warmth and water.")
def ends(c):
    page(c, FULL, 2.6)
    texts = (("light", "#B45309", ("a molecule that", "takes the light in")), ("water", WATER, ("an atom that water", "can replace")),
             ("the radical OH", AIR, ("a hydrogen atom", "that can be taken")), ("living things", LIFE, ("an enzyme that fits,", "warmth, water")))
    for k, (name, ink, needs) in enumerate(texts):
        x0 = 0.15 + 3.31 * k
        x = x0 + 1.6
        card(c, x0, 0.3, x0 + 3.2, 6.3, color=ink, fill=tint(ink, 0.93))
        words(c, x, 5.85, rf"\textbf{{{name}}}", ink)
        words(c, x, 1.95, "it needs", GREY, size=FINE)
        for i, t in enumerate(needs):
            words(c, x, 1.4 - 0.48 * i, t, size=FINE)
        y = 4.05
        if k == 0:
            sun(c, x, y, 0.72)
        elif k == 1:
            drop(c, x, y - 0.35, 0.62)
        elif k == 2:
            c.circle((x - 0.35, y), 0.62, color="#B91C1C", fill="#FCA5A5", width=1.2)
            c.circle((x + 0.5, y + 0.25), 0.4, color=INK, fill="white", width=1.2)
            words(c, x - 0.35, y, "O")
            words(c, x + 0.5, y + 0.25, "H")
            c.point((x - 1.18, y), color=INK, r=2.2)
        else:
            for a, b, t in ((x - 0.35, y + 0.8, 15), (x + 0.45, y + 0.02, -12), (x - 0.3, y - 0.75, 8)):
                germ(c, a, b, t)


def germ(c, x, y, deg, s=0.55):
    """A small bacterium with a tail, turned by deg degrees."""
    a = math.radians(deg)
    put = lambda u, v: (x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a)))
    t = np.linspace(-math.pi / 2, math.pi / 2, 14)
    out = [put(0.5 + 0.35 * math.cos(v), 0.35 * math.sin(v)) for v in t] + [put(-0.5 - 0.35 * math.cos(v), -0.35 * math.sin(v)) for v in t]
    c.path([put(-0.85 - 0.045 * k, 0.12 * math.sin(k * 0.8)) for k in range(18)], color=LIFE, width=0.9)
    c.polygon(out, fill=tint(LIFE, 0.5), color=LIFE, width=1.1)


# ------------------------------------------------------------------------------------------------ the lab
def glass(c, x, y, w, h, level, colour, square=None):
    """A clear glass that stands on (x, y). square is the colour of a piece of cloth in it."""
    wide = lambda v: w / 2 * (0.82 + 0.18 * v)
    top = level * h
    c.polygon([(x - wide(0), y), (x + wide(0), y), (x + wide(level), y + top), (x - wide(level), y + top)], fill=colour, color=None, layer=FILL)
    if square:
        c.polygon([(x - 0.55 * wide(0), y + 0.1), (x + 0.6 * wide(0), y + 0.16), (x + 0.5 * wide(0), y + 0.62 * top), (x - 0.62 * wide(0), y + 0.55 * top)], fill=square, color=INK, width=0.5)
    c.segment((x - wide(level), y + top), (x + wide(level), y + top), color=GREY, width=0.7)
    c.path([(x - wide(1), y + h), (x - wide(0), y), (x + wide(0), y), (x + wide(1), y + h)], color=INK, width=1.3)


@figure("e2-02-lab-cloth-holds-back", size=(FULL, 3.2), kind="apparatus",
        alt="Two rows of six glasses. Above a deep yellow bath with a square of cloth, then five glasses with a little yellow in the first one and nearly clear water in the others; the last one has the yellow square in it. Below a purple bath, then five glasses that go from pale purple to clear; the last one has a nearly white square. At the right a dark plate with three dried drops: one with a white ring, two without.")
def lab(c):
    page(c, FULL, 3.2)
    yellow, purple = "#E9A800", "#7E3F98"
    for y, ink, name, share, square in ((4.75, yellow, "yellow row: turmeric", (0.9, 0.16, 0.08, 0.04, 0.02, 0.01), "#F2C84B"), (1.15, purple, "purple row: cabbage and salt", (0.75, 0.3, 0.12, 0.05, 0.02, 0.0), "#EFE6F2")):
        for k in range(6):
            x = 0.95 + (0 if k == 0 else 0.45) + 1.42 * k
            glass(c, x, y, 1.15, 1.6, 0.66, tint(ink, 1 - share[k]) if share[k] else "#F3F8FB", tint(ink, 0.45) if k == 0 and ink == purple else square if k in (0, 5) else None)
            words(c, x, y - 0.36, "bath" if k == 0 else str(k), size=FINE)
        words(c, 0.35, y + 2.1, name, "#92600A" if ink == yellow else purple, pos="right")
        c.arrow((1.62, y + 1.78), (8.4, y + 1.78), color=GREY, width=1.0)
    words(c, 8.4, 7.05, "the square goes along", GREY, pos="left", size=FINE)
    c.circle((11.45, 4.6), 1.65, color=INK, fill="#1F2937", width=1.3)
    for a, b, said in ((10.7, 5.15, "glass 1"), (12.2, 5.15, "glass 5"), (11.45, 3.85, "tap water")):
        if said == "glass 1":
            c.circle((a, b), 0.27, color="white", fill=None, width=2.0)
        else:
            c.circle((a, b), 0.27, color="#6B7280", fill=None, width=0.6, dash="dashed")
        words(c, a, b - 0.52, said, "white", size=FINE)
    words(c, 11.45, 6.65, "dark plate, dried drops", size=FINE)
    lines(c, 9.75, 2.35, ["A ring of salt stays from", "the first rinse. From the", "fifth we expect none."], pos="right", size=FINE)


_ = COMPUTED
