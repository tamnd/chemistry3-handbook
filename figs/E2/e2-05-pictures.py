"""E2, Chapter 5: the pictures of a street, a lid, a box over a city, grains to one scale, and the way into the lung."""

from _e2_02 import flake
from _e2_03 import car
from _e2_05 import (
    AIR,
    BLUE,
    COMPUTED,
    DUST,
    FINE,
    FULL,
    GREY,
    HAZE,
    INK,
    LIFE,
    NO2,
    O3,
    SOIL,
    STUFF,
    VIOLET,
    WATER,
    ball,
    card,
    chimney,
    fade,
    figure,
    flow,
    ground,
    hills,
    house,
    lines,
    math,
    mix,
    np,
    page,
    person,
    smoke,
    sun,
    tint,
    tower,
    words,
)
from chb.figlib import photo

COLOURS = "real"
NIGHT = "#4B4A45"


def frame(c, x0, y0, x1, y1, width=1.0):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=INK, width=width)


def patch(c, x0, y0, x1, y1, colour):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=colour, color=None)


# ------------------------------------------------------------------------------------------------ the opening
def street_row(c, x, y, wall, lit, roof):
    """Five houses of one street over (x, y), 6.3 wide. Gives the mouths of their chimneys."""
    out = []
    for u, w, h in ((0.75, 1.3, 1.7), (2.0, 1.2, 2.2), (3.2, 1.2, 1.6), (4.4, 1.2, 2.0), (5.6, 1.2, 1.75)):
        a, b = x + u - w / 2, x + u + w / 2
        c.polygon([(b - 0.42, y + h), (b - 0.16, y + h), (b - 0.16, y + h + 0.95), (b - 0.42, y + h + 0.95)], fill=roof, color=INK, width=0.7)
        c.polygon([(a, y), (b, y), (b, y + h), (a, y + h)], fill=wall, color=INK, width=0.9)
        c.polygon([(a - 0.05, y + h), (b + 0.05, y + h), (b - 0.22, y + h + 0.5), (a + 0.22, y + h + 0.5)], fill=roof, color=INK, width=0.9)
        for i in range(int((h - 0.55) / 0.5)):
            for s in (-0.27, 0.27):
                m, n = x + u + s, y + 0.78 + 0.5 * i
                c.polygon([(m - 0.12, n - 0.14), (m + 0.12, n - 0.14), (m + 0.12, n + 0.14), (m - 0.12, n + 0.14)], fill=lit, color=INK, width=0.5)
        c.polygon([(x + u - 0.13, y), (x + u + 0.13, y), (x + u + 0.13, y + 0.45), (x + u - 0.13, y + 0.45)], fill=roof, color=INK, width=0.5)
        out.append((b - 0.29, y + h + 0.95))
    return out


@figure("e2-05-opening-one-street-two-skies", size=(FULL, 3.4), kind="story",
        alt="The same five houses twice. Left a dark December morning: smoke comes out of every chimney and spreads under a low grey lid, fog lies in the street, the windows are lit, and a person with a scarf stands at a lamp. Right a summer noon: a bright sun, a blue sky, a brown haze over the roofs, no smoke from the chimneys, and three cars in the street.")
def opening(c):
    page(c, FULL, 3.4)
    y0, y1, w = 0.95, 8.5, 6.55
    a, b, g = 0.05, 6.86, 1.75
    fade(c, a, a + w, g, y1, "#8C867A", NIGHT)
    patch(c, a, y0, a + w, g, "#57534E")
    mouths = street_row(c, a + 0.1, g, "#7C7468", "#FDE68A", "#443F3A")
    for k, (x, y) in enumerate(mouths):
        smoke(c, x, y, long=0.75, high=5.55 + 0.25 * (k % 2) - y + 0.9, wide=0.55, color="#3F3B36", k=0.05, lean=(0.35, -0.3, 0.3, -0.25, -0.35)[k], n=8)
    for x, y, r in ((0.8, 7.3, 0.6), (1.8, 7.45, 0.7), (2.9, 7.35, 0.65), (4.0, 7.5, 0.7), (5.0, 7.35, 0.65), (5.85, 7.45, 0.6)):
        c.circle((x, y), r, fill=mix("#3F3B36", 0.12), color=None)
    patch(c, a, 7.4, a + w, y1, mix("#3F3B36", 0.12))
    for x, y, r in ((0.55, 1.95, 0.4), (1.3, 1.85, 0.45), (5.35, 1.9, 0.45), (6.1, 2.0, 0.42)):
        c.circle((x, y), r, fill="#A39C8F", color=None)
    c.segment((2.62, 1.3), (2.62, 3.1), color="#111827", width=2.0)
    c.circle((2.62, 3.25), 0.42, fill="#B9A67A", color=None)
    c.circle((2.62, 3.25), 0.17, fill="#FDE68A", color=INK, width=0.8)
    person(c, 3.4, 1.2, 0.85, color="#111827")
    c.segment((3.25, 2.18), (3.55, 2.18), color=STUFF, width=3.0)
    frame(c, a, y0, a + w, y1)
    fade(c, b, b + w, 5.6, y1, "#CFE3F1", "#7FB2DC")
    fade(c, b, b + w, 5.0, 5.75, "#C9A468", "#CFE3F1", n=20)
    fade(c, b, b + w, g, 5.0, "#E9DCC0", "#C9A468")
    patch(c, b, y0, b + w, g, "#A8A29E")
    street_row(c, b + 0.1, g, "#F1E3CB", "#DBEAFE", "#B4694B")
    sun(c, b + 5.2, 7.35, 0.55)
    for x, colour in ((1.25, "#1D4ED8"), (3.3, "#E5E7EB"), (5.3, "#BE123C")):
        car(c, b + x, 1.12, 1.55, colour)
    frame(c, b, y0, b + w, y1)
    words(c, a + w / 2, 0.42, "December, in the morning")
    words(c, b + w / 2, 0.42, "July, at noon")


# ------------------------------------------------------------------------------------------------ the lid and the box
def town(c, x, y):
    """A small town over (x, y), 5.6 wide. Gives the mouths of its three chimneys."""
    out = []
    for u, w, h in ((0.5, 0.75, 0.55), (4.55, 0.8, 0.55), (5.4, 0.7, 0.5)):
        house(c, x + u, y, w, h, chimney=False)
    tower(c, x + 2.0, y, 0.6, 1.15)
    tower(c, x + 3.75, y, 0.55, 1.35)
    for u, h in ((1.35, 1.6), (2.75, 1.75), (5.0, 1.55)):
        out.append(chimney(c, x + u, y, h))
    return out


@figure("e2-05-lid", size=(FULL, 3.0), kind="drawing",
        alt="The same town with three chimneys twice. Left the air gets paler blue and colder with the height, and the smoke rises high above the town and thins out. Right a layer of warm air in red lies above the town. The smoke rises as far as this layer, stops and spreads out under it, so that brown air fills the space over the roofs.")
def lid(c):
    page(c, FULL, 3.0)
    y1, g, w = 7.45, 1.35, 6.5
    a, b, top = 0.05, 6.9, 4.35
    fade(c, a, a + w, g, y1, "#F4F9FD", "#A9CBE8")
    ground(c, a, a + w, g)
    for k, (x, y) in enumerate(town(c, a + 0.4, g)):
        smoke(c, x, y, long=1.5, high=3.6 - 0.2 * k, wide=0.85, k=0.35, lean=0.35, n=10)
    fade(c, b, b + w, g, top, "#D5C29B", "#B7985F")
    fade(c, b, b + w, top, top + 1.0, "#FCD9CF", "#FBE7DF")
    fade(c, b, b + w, top + 1.0, y1, "#FBE7DF", "#CFE0F0")
    ground(c, b, b + w, g)
    for k, (x, y) in enumerate(town(c, b + 0.4, g)):
        for s in (-1, 1):
            for i in range(4):
                u = x + s * (0.3 + 0.36 * i)
                if b + 0.3 < u < b + w - 0.3:
                    c.circle((u, top - 0.22 - 0.03 * i), 0.24 - 0.03 * i, fill=mix(DUST, 0.42 + 0.1 * i), color=None)
        smoke(c, x, y, long=0.0, high=top - 0.35 - y, wide=0.22, k=0.3, lean=0.0, n=6)
    c.segment((b, top), (b + w, top), color=STUFF, width=2.2)
    words(c, b + w / 2, top + 0.52, r"\textbf{warm air}", STUFF)
    words(c, b + w / 2, 6.85, "cold", AIR)
    words(c, b + 0.2, 1.75 + 1.65, "cold", AIR, pos="right")
    words(c, a + 0.2, 6.95, "cold", AIR, pos="right")
    words(c, a + 0.2, 1.75 + 1.65, "mild", STUFF, pos="right")
    for x0 in (a, b):
        frame(c, x0, g - 0.22, x0 + w, y1)
    words(c, a + w / 2, 0.5, "cold air above: the smoke gets away")
    words(c, b + w / 2, 0.5, "warm air above: the smoke stays")


@figure("e2-05-box-over-a-city", size=(FULL, 3.0), kind="drawing",
        alt="A long box over a city. A dashed line at 1000 metres and a full line at 200 metres are two places of the lid. Clean air blows in from the left with 2 metres in a second. Smoke rises from the ground, 1 microgram from each square metre in a second. Brown air goes out on the right. The city is 20 kilometres long. At the right stands: lid at 1000 metres, 10 micrograms in a cubic metre; lid at 200 metres, 50.")
def box(c):
    page(c, FULL, 3.0)
    x0, x1, g, low, high = 2.6, 9.6, 1.55, 2.6, 6.8
    patch(c, x0, low, x1, high, mix(HAZE, 0.88))
    patch(c, x0, g, x1, low, mix(HAZE, 0.42))
    ground(c, 0.2, 13.2, g)
    for u, w, h in ((3.1, 0.45, 0.5), (4.3, 0.4, 0.65), (5.5, 0.45, 0.45), (6.6, 0.4, 0.7), (7.8, 0.45, 0.5), (8.9, 0.4, 0.6)):
        tower(c, u, g, w, h)
    for u in (3.7, 4.9, 6.05, 7.2, 8.35):
        flow(c, (u, g - 0.02), (u, g + 0.82), 0.09, color=DUST)
    c.segment((x0, high), (x1, high), color=COMPUTED, width=2.0, dash="dashed")
    c.segment((x0, low), (x1, low), color=STUFF, width=2.6)
    for x in (x0, x1):
        c.segment((x, g), (x, high), color=GREY, width=0.8, dash="dotted")
    words(c, 6.1, high + 0.35, "the lid at 1000 m", COMPUTED)
    words(c, 6.1, low + 0.35, "the lid at 200 m", STUFF)
    for y in (2.08, 3.6, 5.6):
        flow(c, (0.35, y), (2.3, y), 0.16, color=AIR)
        flow(c, (9.85, y), (11.0, y), 0.16, color=HAZE if y > low else NO2)
    words(c, 1.3, 4.95, "clean air", AIR)
    words(c, 1.3, 4.45, "2 m/s", AIR)
    words(c, 12.2, 5.85, r"\textbf{10}", COMPUTED)
    words(c, 12.2, 5.35, "µg/m$^3$", COMPUTED, size=FINE)
    words(c, 12.2, 2.33, r"\textbf{50}", STUFF)
    words(c, 12.2, 1.83, "µg/m$^3$", STUFF, size=FINE)
    c.arrow((x0, 1.05), (x1, 1.05), color=INK, width=0.9, both=True)
    words(c, 6.1, 0.72, "20 km")
    words(c, 6.1, 0.27, "from each square metre 1 µg in a second", DUST, size=FINE)


# ------------------------------------------------------------------------------------------------ two smogs, and the suburb
def dial(c, x, y, r, start, end, colour, whole=False):
    """A clock of twelve hours with a coloured part from `start` to `end` hours."""
    c.circle((x, y), r, fill=mix(colour, 0.55) if whole else "white", color=INK, width=1.4)
    if not whole:
        a = np.radians(90 - 30 * np.linspace(start, end, 30))
        c.polygon([(x, y), *[(x + r * math.cos(t), y + r * math.sin(t)) for t in a]], fill=mix(colour, 0.45), color=None)
        c.circle((x, y), r, color=INK, width=1.4)
    for k in range(12):
        t = math.radians(30 * k)
        c.segment((x + 0.84 * r * math.cos(t), y + 0.84 * r * math.sin(t)), (x + 0.96 * r * math.cos(t), y + 0.96 * r * math.sin(t)), color=INK, width=0.8)


@figure("e2-05-two-smogs", size=(FULL, 3.6), kind="drawing",
        alt="A table with two columns, London 1952 and Los Angeles. Season: winter, summer. Worst hour: day and night, with a clock that is coloured all round; early afternoon, with a clock coloured from noon to two. Weather: cold, fog, no wind; hot, bright sun, no fog. Source: coal fires; cars. The gas: sulfur dioxide, with soot; ozone, made in the air. A last line for both: a lid of warm air.")
def two(c):
    page(c, FULL, 3.6)
    a, b, w, top = 2.55, 8.1, 5.3, 8.95
    for x, name, colour in ((a, "London, 1952", DUST), (b, "Los Angeles, in summer", NO2)):
        card(c, x, 1.15, x + w, top, width=0.9, fill=mix(colour, 0.93))
        words(c, x + w / 2, 8.5, rf"\textbf{{{name}}}", colour)
    rows = (("season", 7.45), ("worst hour", 6.2), ("weather", 4.85), ("source", 3.35), ("the gas", 1.95))
    for name, y in rows:
        words(c, 0.1, y, name, GREY, pos="right")
    for y in (6.9, 5.5, 4.15, 2.6):
        for x in (a, b):
            c.segment((x + 0.2, y), (x + w - 0.2, y), color=tint(GREY, 0.65), width=0.6)
    s, t = a + 2.0, b + 2.0
    for k in range(3):
        flake(c, a + 0.6 + 0.42 * k, 7.45 + 0.12 * (k % 2), 0.2)
    words(c, s, 7.45, "winter", pos="right")
    sun(c, b + 1.0, 7.45, 0.26)
    words(c, t, 7.45, "summer", pos="right")
    dial(c, a + 1.0, 6.2, 0.54, 0, 12, DUST, whole=True)
    lines(c, s, 6.43, ("day and night,", "for five days"))
    dial(c, b + 1.0, 6.2, 0.54, 0, 2, O3)
    lines(c, t, 6.43, ("after noon,", "about 13 h"))
    for k in range(4):
        c.segment((a + 0.45 + 0.1 * (k % 2), 4.5 + 0.22 * k), (a + 1.45 + 0.1 * (k % 2), 4.5 + 0.22 * k), color=GREY, width=2.2)
    lines(c, s, 5.05, ("cold, fog,", "hardly any wind"))
    sun(c, b + 0.75, 5.05, 0.2)
    c.arrow((b + 1.25, 5.15), (b + 1.25, 4.55), color=NO2, width=1.2)
    lines(c, t, 5.05, ("bright sun,", "no fog"))
    x, y = house(c, a + 0.85, 2.8, 0.85, 0.45)
    smoke(c, x, y, long=0.5, high=0.35, wide=0.22, k=0.2, lean=0.5, n=5)
    words(c, s, 3.35, "coal fires", pos="right")
    car(c, b + 1.0, 3.05, 1.45)
    words(c, t, 3.35, "cars", pos="right")
    ball(c, a + 1.0, 1.95, "SO2", 0.26)
    lines(c, s, 2.18, ("sulfur dioxide,", "and soot"))
    ball(c, b + 1.0, 1.95, "O3", 0.26)
    lines(c, t, 2.18, ("ozone, made", "in the air"))
    words(c, 0.1, 0.55, "both", GREY, pos="right")
    c.polygon([(a, 0.2), (b + w, 0.2), (b + w, 0.88), (a, 0.88)], fill="#FCD9CF", color=STUFF, width=1.0)
    words(c, (a + b + w) / 2, 0.54, "a lid of warm air", STUFF)


@figure("e2-05-ozone-in-the-suburb", size=(FULL, 2.8), kind="drawing",
        alt="A strip of land from the sea on the left to the mountains on the right. Wind blows inland. Over Los Angeles many cars and houses stand under brown air with few red ozone dots. Over Riverside, behind it, stand few houses under many red dots. The numbers are 59 ppb over Los Angeles and 94 ppb over Riverside.")
def suburb(c):
    page(c, FULL, 2.8)
    g, y1 = 1.55, 6.35
    fade(c, 0.05, 13.4, g, y1, "#F6EBD5", "#DCEAF5")
    hills(c, 9.6, 13.4, g, ((12.9, 2.5, 0.65), (11.9, 0.0, 0.5)))
    c.polygon([(0.05, 0.95), (1.9, 0.95), (1.9, 1.35), (1.7, 1.42), (0.05, 1.42)], fill=tint(BLUE, 0.35), color=WATER, width=1.0)
    ground(c, 1.8, 13.4, g, low=0.6)
    for u, w, h in ((3.0, 0.5, 1.0), (3.6, 0.55, 1.7), (4.25, 0.5, 1.35), (4.9, 0.55, 2.0), (5.5, 0.5, 1.15)):
        tower(c, u, g, w, h)
    for u, colour in ((2.35, "#1D4ED8"), (6.2, "#94A3B8"), (7.1, "#BE123C")):
        car(c, u, g, 0.75, colour)
    for u in (9.2, 10.1, 11.0):
        house(c, u, g, 0.62, 0.45, chimney=False)
    for u in (7.75, 8.35):
        c.segment((u, g), (u, g + 0.45), color=SOIL, width=2.0)
        c.circle((u, g + 0.65), 0.28, fill=mix(LIFE, 0.45), color=LIFE, width=0.8)
    rnd, got = np.random.default_rng(5), []
    while len(got) < 90:
        x, y = rnd.uniform(2.2, 11.9), rnd.uniform(3.75, 5.2)
        if rnd.uniform() < ((x - 1.2) / 10.7) ** 1.3 and all(math.hypot(x - p, y - q) > 0.2 for p, q in got):
            got.append((x, y))
    for x, y in got:
        c.circle((x, y), 0.075, fill=O3, color=None)
    flow(c, (0.5, 3.2), (2.3, 3.2), 0.2, color=AIR)
    words(c, 1.3, 3.75, "wind", AIR)
    flow(c, (6.3, 3.2), (8.6, 3.2), 0.2, color=AIR, text="some hours of sun", side=-90, size=FINE)
    words(c, 4.25, 5.75, r"\textbf{59 ppb}", O3)
    words(c, 10.1, 5.75, r"\textbf{94 ppb}", O3)
    frame(c, 0.05, 0.95, 13.4, y1)
    words(c, 1.0, 0.5, "sea", WATER)
    words(c, 4.25, 0.5, "Los Angeles")
    words(c, 10.1, 0.5, "Riverside, 75 km further")


@figure("e2-05-spotted-leaf", size=(FULL, 2.45), kind="photograph",
        alt="A photograph of a green leaf from near by. Many small dark brown dots lie between its veins. The veins themselves are green.")
def leaf_photo(c):
    page(c, FULL, 2.45)
    p = photo.show(c, photo.read("photos/ozone-on-a-leaf"), width=7.2, credit=False)
    return p


# ------------------------------------------------------------------------------------------------ sizes
@figure("e2-05-sizes", size=(FULL, 2.7), kind="drawing",
        alt="To one scale: at the left the edge of a hair, so wide that it goes far out of the picture. Beside it a grain of 10 micrometres, about as large as a coin in the picture, a grain of 2.5 micrometres, a quarter as wide, and seven grains of 0.3 micrometres, which are small dots. Below a bar of 10 micrometres.")
def sizes(c):
    page(c, FULL, 2.7)
    k = 0.32                                     # cm of the picture for one micrometre
    y0, y1, edge = 0.25, 6.6, 3.7
    for i in range(24):
        s = i / 24
        patch(c, 0.05 + (edge - 0.05) * s, y0, edge, y1, mix("#7A4B2A", 0.3 + 0.35 * s))
    for j, y in enumerate(np.arange(0.9, 6.5, 1.15)):
        c.path([(0.05, y - 0.25), (1.5, y + 0.1 * (-1) ** j), (2.9, y - 0.05), (edge, y + 0.3)], color="#5B3419", width=1.1)
    c.segment((edge, y0), (edge, y1), color="#5B3419", width=2.0)
    words(c, 1.85, 6.95, "a hair, 70 µm", "#7A4B2A")
    x, y = 6.05, 3.9
    turn = np.linspace(0, 2 * math.pi, 40, endpoint=False)
    c.polygon([(x + 5 * k * (1 + 0.035 * math.sin(3 * t) + 0.02 * math.cos(7 * t)) * math.cos(t), y + 5 * k * (1 + 0.035 * math.sin(3 * t) + 0.02 * math.cos(7 * t)) * math.sin(t)) for t in turn],
              fill=mix(SOIL, 0.55), color=SOIL, width=1.3)
    words(c, x, y, "10 µm")
    x = 9.2
    c.circle((x, y), 1.25 * k, fill=mix(DUST, 0.5), color=INK, width=1.1)
    words(c, x, y - 0.8, "2.5 µm")
    for u, v in ((11.2, 4.3), (11.75, 3.75), (12.3, 4.4), (11.5, 4.9), (12.75, 3.8), (12.05, 3.35), (12.85, 4.95)):
        c.circle((u, v), 0.15 * k, fill=INK, color=None)
    words(c, 12.05, y - 0.9, "0.3 µm")
    c.arrow((5.0, 0.95), (5.0 + 10 * k, 0.95), color=INK, width=1.0, both=True)
    words(c, 5.0 + 5 * k, 0.55, "10 µm", size=FINE)
    words(c, 9.2, 5.95, "too small to see one", GREY, pos="right", size=FINE)
    words(c, 9.2, 6.4, "from here on:", GREY, pos="right", size=FINE)


@figure("e2-05-one-against-37000", size=(FULL, 2.9), kind="drawing",
        alt="Left one large ball, a grain of 10 micrometres. Right a cloud of 713 small dots, a part of the 37,000 grains of 0.3 micrometres that weigh as much. Under the ball a short arrow down: 100 metres in six hours. Under the cloud: 100 metres in half a year.")
def against(c):
    page(c, FULL, 2.9)
    x, y, r = 2.75, 4.45, 2.3
    c.circle((x, y), r, n=90, fill=mix(SOIL, 0.6), color=SOIL, width=1.5)
    words(c, x, y + 0.23, "1 grain")
    words(c, x, y - 0.27, "of 10 µm")
    words(c, 5.75, y, "=", size="large")
    small = r * 0.03
    rnd, got, s = np.random.default_rng(8), [], 0.19
    for row in range(-15, 16):
        for i in range(-20, 21):
            u, v = 9.9 + (i + 0.5 * (row % 2)) * s + rnd.uniform(-0.022, 0.022), 4.45 + row * s * 0.866 + rnd.uniform(-0.022, 0.022)
            if ((u - 9.9) / 3.35) ** 2 + ((v - 4.45) / 2.5) ** 2 < 1 and not (abs(u - 9.9) < 1.75 and abs(v - 4.45) < 0.62):
                got.append((u, v))
    for p in got:
        c.circle(p, small, n=10, fill=DUST, color=None)
    words(c, 9.9, y + 0.23, "37,000 grains")
    words(c, 9.9, y - 0.27, "of 0.3 µm")
    c.arrow((0.6, 1.65), (0.6, 0.35), color=SOIL, width=1.8)
    lines(c, 0.95, 1.22, ("falls 100 m", "in six hours"))
    c.arrow((8.1, 1.4), (8.1, 1.05), color=DUST, width=1.2)
    lines(c, 8.5, 1.22, ("fall 100 m", "in half a year"))
    words(c, 13.3, 7.05, "a part of them", GREY, pos="left", size=FINE)


# ------------------------------------------------------------------------------------------------ the lung, the glass, the wrong remedy
def tubes(c, x, y, deg, long, wide, left, inside):
    """A tube that forks again and again."""
    a = math.radians(deg)
    u, v = x + long * math.cos(a), y + long * math.sin(a)
    if not inside(u, v):
        return
    c.segment((x, y), (u, v), color=mix(STUFF, 0.35), width=wide)
    if left:
        for s in (-1, 1):
            tubes(c, u, v, deg + s * 33, long * 0.8, wide * 0.72, left - 1, inside)


def wedge(c, x, y0, y1, wide, thin, colour):
    """An arrow down that gets thinner on its way, because grains are left behind."""
    c.polygon([(x - wide / 2, y0), (x + wide / 2, y0), (x + thin / 2, y1 + 0.3), (x - thin / 2, y1 + 0.3)], fill=colour, color=None)
    c.polygon([(x - thin / 2 - 0.11, y1 + 0.32), (x + thin / 2 + 0.11, y1 + 0.32), (x, y1)], fill=colour, color=None)


@figure("e2-05-lung-map", size=(FULL, 3.5), kind="drawing",
        alt="Left a map of the way of the breath: nose, throat, windpipe and two lungs with tubes that fork seven times. Right three arrows that go down beside it. The one for 10 micrometres is wide at the nose and very thin where it ends deep in the lung. The one for 2.5 micrometres stays wider. The one for finer grains stays nearly as wide as it began. Below stands: some may even get into the blood.")
def lung(c):
    page(c, FULL, 3.5)
    m, pink = 3.1, mix(STUFF, 0.88)
    for s in (-1, 1):
        shape = [(0.35, 5.2), (0.95, 5.55), (1.65, 5.0), (2.25, 3.6), (2.5, 2.0), (2.35, 0.75), (1.5, 0.85), (0.75, 1.25), (0.5, 2.3), (0.4, 3.8)]
        t = np.linspace(0, len(shape), 120, endpoint=False)
        pts = []
        for q in t:                                              # a closed line through the points, rounded
            i, f = int(q), q - int(q)
            p = [np.array(shape[(i + j) % len(shape)]) for j in (-1, 0, 1, 2)]
            pts.append(tuple(0.5 * (2 * p[1] + (p[2] - p[0]) * f + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * f**2 + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * f**3)))
        edge = [(m + s * u, v) for u, v in pts]
        c.polygon(edge, fill=pink, color=STUFF, width=1.2)

        def inside(u, v, s=s, pts=pts):
            p = s * (u - m)
            hit, n = False, len(pts)
            for i in range(n):
                (x1, y1), (x2, y2) = pts[i], pts[i - 1]
                if (y1 > v) != (y2 > v) and p < (x2 - x1) * (v - y1) / (y2 - y1) + x1:
                    hit = not hit
            return hit

        c.segment((m, 4.75), (m + s * 0.72, 4.0), color=mix(STUFF, 0.35), width=6)
        for deg, long in ((58, 0.55), (0, 0.6), (-62, 0.85)):
            tubes(c, m + s * 0.72, 4.0, deg if s > 0 else 180 - deg, long, 4, 5, inside)
    c.segment((m, 6.75), (m, 4.7), color=mix(STUFF, 0.35), width=8)
    face = [(3.95, 6.1), (3.95, 6.75), (4.3, 7.3), (4.25, 8.1), (3.6, 8.7), (2.6, 8.7), (2.0, 8.2), (1.95, 7.75), (1.6, 7.3), (1.95, 7.15), (1.9, 6.85), (2.0, 6.55), (2.6, 6.45), (2.6, 6.1)]
    c.path(face, color=INK, width=1.4)
    c.path([(1.75, 7.33), (2.35, 7.55), (2.95, 7.3), (m, 6.75)], color=mix(STUFF, 0.35), width=6)
    c.arrow((0.55, 7.05), (1.5, 7.27), color=AIR, width=1.6)
    words(c, 0.75, 7.5, "breath", AIR, size=FINE)
    for y, text in ((7.35, "nose"), (6.55, "throat"), (4.75, "large tubes"), (2.0, "finest tubes")):
        words(c, 6.0, y, text, GREY, pos="right")
    for y, to in ((7.35, 3.0), (6.55, 3.3), (4.75, 3.65), (2.0, 5.3)):
        c.segment((5.9, y), (to, y), color=tint(GREY, 0.35), width=0.6, dash="dotted")
    for x, wide, thin, colour, name in ((9.1, 0.9, 0.05, SOIL, "10 µm"), (10.85, 0.9, 0.3, DUST, "2.5 µm"), (12.6, 0.9, 0.62, "#1F2328", "0.3 µm")):
        words(c, x, 8.35, rf"\textbf{{{name}}}", colour)
        wedge(c, x, 7.95, 1.5, wide, thin, mix(colour, 0.35))
    words(c, 10.85, 0.95, "some may even get", STUFF)
    words(c, 10.85, 0.48, "into the blood", STUFF)


def glass(c, x, y, w, h):
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color=INK, width=1.8)


@figure("e2-05-lab-glass-with-a-lid", size=(FULL, 2.7), kind="drawing",
        alt="Two glasses on a table with a sheet of white paper behind them. Each is half full of violet water. Over the violet water is a spoon with its back up, and a thin stream of clear water runs from a jug over it. Left the violet water is cold and the clear water is warm, right the violet water is warm and the clear water is cold. Both glasses have a label: not a drink.")
def lab(c):
    page(c, FULL, 2.7)
    g = 0.95
    ground(c, 0.1, 13.35, g)
    for x, below, above, cb, ca, name in ((3.0, "cold", "warm", WATER, STUFF, "glass one"), (9.8, "warm", "cold", STUFF, WATER, "glass two")):
        c.polygon([(x - 1.6, g), (x + 1.8, g), (x + 1.8, 5.2), (x - 1.6, 5.2)], fill="#FBFBFB", color=GREY, width=0.7)
        c.polygon([(x - 0.95, g + 0.04), (x + 0.95, g + 0.04), (x + 0.95, 2.6), (x - 0.95, 2.6)], fill=mix(VIOLET, 0.45), color=None)
        glass(c, x, g + 0.03, 1.9, 3.35)
        c.polygon([(x - 0.65, 1.12), (x + 0.65, 1.12), (x + 0.65, 2.0), (x - 0.65, 2.0)], fill="white", color=GREY, width=0.5)
        lines(c, x, 1.79, ("NOT A", "DRINK"), pos="center", size=FINE)
        a = np.linspace(0, math.pi, 24)
        c.polygon([(x - 0.12 + 0.42 * math.cos(t), 2.78 + 0.2 * math.sin(t)) for t in a], fill="#D1D5DB", color=INK, width=0.9)
        c.segment((x + 0.28, 2.82), (x + 1.08, 5.0), color=INK, width=2.6)
        c.path([(x - 0.78, 5.38), (x - 0.42, 5.2), (x - 0.25, 4.6), (x - 0.15, 3.0)], color=ca, width=1.6)
        c.path([(x - 0.15, 3.0), (x - 0.5, 2.86), (x - 0.62, 2.62)], color=ca, width=1.4)
        jug = [(x - 0.75, 5.42), (x - 1.1, 6.35), (x - 2.55, 5.8), (x - 2.0, 4.6)]
        c.polygon(jug, fill="white", color=INK, width=1.3)
        c.polygon([(x - 0.8, 5.42), (x - 2.32, 5.36), (x - 1.98, 4.65)], fill=mix(ca, 0.8), color=None)
        words(c, x - 0.35, 6.05, f"{above}, clear", ca, pos="right")
        words(c, x + 1.95, 2.0, f"{below},", cb, pos="right")
        words(c, x + 1.95, 1.55, "violet", VIOLET, pos="right")
        words(c, x, 0.4, name)
    words(c, 5.0, 4.75, "the spoon,", GREY, pos="right", size=FINE)
    words(c, 5.0, 4.32, "back up", GREY, pos="right", size=FINE)


@figure("e2-05-error-one-smog", size=(FULL, 3.3), kind="drawing",
        alt="Four small pictures. Upper row, winter smog: left chimneys smoke under a lid and the air is dark; right the chimneys have green filters, and the air is much clearer. Lower row, summer smog: left chimneys, cars and sun, and many red ozone dots in the air; right the chimneys have the same filters, and there are as many red dots as before.")
def error(c):
    page(c, FULL, 3.3)
    w, h = 5.25, 3.25
    xs, ys = (2.55, 8.1), (4.35, 0.7)
    rnd = np.random.default_rng(4)
    dots = []
    while len(dots) < 38:
        p = (rnd.uniform(0.25, 4.0), rnd.uniform(1.9, 3.0))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.24 for q in dots):
            dots.append(p)
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            if j == 0:
                patch(c, x, y, x + w, y + h, "#8F8A80" if i == 0 else "#E7EDF2")
            else:
                fade(c, x, x + w, y, y + h, "#EFE3C8", "#CFE3F1", n=20)
            ground(c, x, x + w, y + 0.22, low=0.22)
            for u in (0.75, 1.75):
                a, b = chimney(c, x + u, y + 0.22, 1.25, 0.34)
                if i:
                    c.polygon([(a - 0.24, b), (a + 0.24, b), (a + 0.24, b + 0.24), (a - 0.24, b + 0.24)], fill=LIFE, color=INK, width=0.8)
                if j == 0:
                    smoke(c, a, b + 0.24 * i, long=0.7, high=1.0, wide=0.4 if i == 0 else 0.12, color="#3F3B36", k=0.15 if i == 0 else 0.6, lean=0.5, n=7)
            if j:
                sun(c, x + 4.65, y + 2.65, 0.24)
                for u, colour in ((3.0, "#1D4ED8"), (4.4, "#94A3B8")):
                    car(c, x + u, y + 0.22, 1.0, colour)
                for u, v in dots:
                    c.circle((x + u, y + v), 0.075, fill=O3, color=None)
            else:
                house(c, x + 3.1, y + 0.22, 0.75, 0.55, chimney=False)
                house(c, x + 4.2, y + 0.22, 0.8, 0.6, chimney=False)
            frame(c, x, y, x + w, y + h)
    words(c, xs[0] + w / 2, 8.0, "no filters")
    words(c, xs[1] + w / 2, 8.0, "with filters", LIFE)
    for y, name, more in ((6.0, "winter smog", ("", "")), (2.35, "summer smog", ("ozone", ""))):
        words(c, 0.1, y + 0.2, rf"\textbf{{{name.split()[0]}}}", pos="right")
        words(c, 0.1, y - 0.28, rf"\textbf{{{name.split()[1]}}}", pos="right")
        if more[0]:
            c.circle((0.25, y - 0.95), 0.075, fill=O3, color=None)
            words(c, 0.5, y - 0.95, more[0], O3, pos="right")
    words(c, xs[1] + w / 2, 0.32, "as much ozone as before", O3)
    words(c, xs[0] + w / 2, 0.32, "light makes it from exhaust", GREY, size=FINE)


# ------------------------------------------------------------------------------------------------ the summary
@figure("e2-05-summary-smog", size=(FULL, 3.6), kind="drawing",
        alt="A table of three columns: winter smog, summer smog and the fine dust of both. Source: coal fires; cars and other exhaust; soot, and gases. Weather: cold, a lid for days; sun, a lid. Reaction: sulfur dioxide becomes sulfuric acid in a drop; light, nitrogen dioxide and fumes make ozone; ammonia and nitric acid make a salt. Bad hour: day and night; after noon; the last days under a lid. One number each: 4000 to 12,000 deaths in London in 1952; 60 ppb of ozone at 13 h in Los Angeles; 1.08 times the death rate for 10 micrograms more.")
def summary(c):
    page(c, FULL, 3.6)
    left, w, gap = 1.75, 3.75, 0.14
    cols = (("winter smog", DUST), ("summer smog", NO2), ("fine dust", "#1F2328"))
    said = ((("coal fires", ""), ("exhaust", "of cars and others"), ("soot, and gases", "of both smogs")),
            (("cold, no wind,", "a lid"), ("bright sun,", "a lid"), ("a lid for days,", "above all in the cold")),
            ((r"$\mathrm{SO_2 \rightarrow H_2SO_4}$", "in a drop of fog"), (r"$\mathrm{NO_2}$, fumes, light", r"$\rightarrow$ ozone"), (r"$\mathrm{NH_3 + HNO_3}$", r"$\rightarrow$ a grain of salt")),
            (("day and night", ""), ("after noon", ""), ("no hour: it grows", "from day to day")),
            ((r"\textbf{4000 to 12,000}", "deaths, London 1952"), (r"\textbf{60 ppb}", "at 13 h, Los Angeles"), (r"\textbf{1.08 times}", "death rate, +10 µg/m$^3$")))
    ys = (6.05, 4.95, 3.75, 2.6, 1.25)
    for name, y in zip(("source", "weather", "reaction", "bad hour", "a number"), ys, strict=True):
        words(c, 0.05, y, name, GREY, pos="right")
    for k, (name, colour) in enumerate(cols):
        x0 = left + k * (w + gap)
        m = x0 + w / 2
        card(c, x0, 0.5, x0 + w, 9.0, fill=mix(colour, 0.94))
        words(c, m, 8.62, rf"\textbf{{{name}}}", colour)
        for y, row in zip(ys, said, strict=True):
            one, two = row[k]
            tone = STUFF if y == ys[-1] else INK
            words(c, m, y + (0.22 if two else 0), one, tone)
            if two:
                words(c, m, y - 0.25, two, tone if y == ys[-1] else INK, size=FINE)
        for y in (6.65, 5.5, 4.35, 3.15, 2.0):
            c.segment((x0 + 0.2, y), (x0 + w - 0.2, y), color=tint(GREY, 0.65), width=0.6)
    a, b, d = (left + k * (w + gap) + w / 2 for k in range(3))
    for u in (-0.7, 0.45):
        x, y = house(c, a + u, 6.85, 0.8, 0.45)
        smoke(c, x, y, long=0.5, high=0.42, wide=0.24, k=0.15, lean=0.4, n=5)
    car(c, b - 0.55, 6.85, 1.5)
    sun(c, b + 1.05, 7.65, 0.28)
    rnd = np.random.default_rng(2)
    for _ in range(46):
        c.circle((d + rnd.uniform(-1.4, 1.4), rnd.uniform(6.95, 8.15)), float(rnd.choice((0.04, 0.05, 0.08))), fill=DUST, color=None)
