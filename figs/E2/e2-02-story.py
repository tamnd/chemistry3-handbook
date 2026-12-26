"""E2, Chapter 2: the pictures that tell. The map with the penguin, the three doors, the road, the wrong idea and the summary."""

from _e2_02 import (
    AIR,
    BLUE,
    COMPUTED,
    FINE,
    FULL,
    GREY,
    INK,
    KAW_DDT,
    LIFE,
    OIL,
    SKY,
    SOIL,
    STUFF,
    WATER,
    WET,
    bubble,
    card,
    clock,
    cloud,
    dots,
    figure,
    fish,
    flake,
    formula,
    ground,
    koc,
    kow,
    lines,
    math,
    np,
    page,
    penguin,
    person,
    room,
    rows,
    sign,
    sun,
    tint,
    words,
)


@figure("e2-02-opening-penguin-map", size=(FULL, 3.1), kind="story",
        alt="A map of the world. In the north, in America and in Asia, there are green fields with a dot of a molecule. At the lower edge lies the ice of the far south, and a penguin stands on it with the same dot in its body. Between them a dashed line with a large question mark.")
def opening(c):
    page(c, FULL, 3.1)
    k = 13.46 / 360
    at = lambda lon, lat: (6.73 + k * lon, 3.85 + 0.0445 * lat)
    room(c, 0, 0, 13.46, 7.45, tint(BLUE, 0.72), None)
    rings = {}
    for r in rows("F4/land-outline/extract/land.csv"):
        rings.setdefault(r["ring"], []).append(at(float(r["lon"]), min(float(r["lat"]), 80)))
    for p in rings.values():
        c.polygon(p, fill="#E3DCC6", color="#A8A08A", width=0.5)
    x = np.linspace(0, 13.46, 200)
    c.polygon([(0, 0), (13.46, 0)] + [(a, 0.62 + 0.08 * math.sin(1.9 * a) + 0.05 * math.sin(5.1 * a)) for a in x[::-1]], fill="white", color="#94A3B8", width=0.8)
    for lon, lat in ((-97, 38), (78, 24), (20, 50)):
        a, b = at(lon, lat)
        c.polygon([(a - 0.4, b - 0.2), (a + 0.3, b - 0.2), (a + 0.42, b + 0.2), (a - 0.28, b + 0.2)], fill=tint(LIFE, 0.3), color=LIFE, width=0.8)
        for i in range(4):
            c.segment((a - 0.3 + 0.18 * i, b - 0.2), (a - 0.18 + 0.18 * i, b + 0.2), color=LIFE, width=0.7)
        dots(c, [(a, b + 0.02)], 2.8)
    px, py = 5.0, 0.55
    penguin(c, px, py, 0.72)
    dots(c, [(px - 0.07, py + 0.5)], 2.8)
    start = at(-97, 38)
    t = np.linspace(0.06, 0.93, 60)
    way = [((1 - s) ** 2 * start[0] + 2 * s * (1 - s) * 2.6 + s**2 * (px - 0.5), (1 - s) ** 2 * start[1] + 2 * s * (1 - s) * 2.4 + s**2 * (py + 1.0)) for s in t]
    c.path(way, color=STUFF, width=1.4, dash="dashed")
    words(c, 2.55, 2.35, r"\Huge\textbf{?}", STUFF)


def door(c, x, y, w, h, ink):
    room(c, x - w / 2, y, x + w / 2, y + h, tint(ink, 0.7), ink, 1.4)
    c.point((x + 0.33 * w, y + 0.45 * h), color=ink, r=1.8)


@figure("e2-02-look-here-first", size=(FULL, 3.2), kind="drawing",
        alt="At the left the formula of DDT, two rings with a chlorine atom each and a group with three chlorine atoms, below it a clock. At the right three doors: to the air with a cloud, to the fat with a fish, and to the soil with a hatch. A dashed arrow with a question mark goes from the molecule to each door.")
def look(c):
    page(c, FULL, 3.2)
    ground(c, 0.3, 13.16, 0.7, GREY)
    formula(c, "ddt", 3.0, 5.6, 0.56)
    words(c, 3.0, 7.3, "DDT", STUFF)
    clock(c, 3.0, 2.1, 0.85)
    words(c, 4.05, 2.1, "how long?", pos="right")
    for x, what, name, ink in ((7.5, "air", "to the air", AIR), (9.9, "life", "to the fat", LIFE), (12.3, "soil", "to the soil", SOIL)):
        door(c, x, 0.7, 1.6, 3.3, ink)
        if what == "life":
            fish(c, x - 0.12, 3.05, 0.42)
        else:
            sign(c, what, x, 3.05, 0.45)
        words(c, x, 4.4, name, ink)
        c.arrow((5.6, 5.9 if what == "air" else 6.2 if what == "life" else 6.5), (x, 4.75), color=STUFF, width=1.2, dash="dashed")
    words(c, 8.3, 6.35, r"\Large\textbf{?}", STUFF)


@figure("e2-02-small-share-large-road", size=(FULL, 3.2), kind="story",
        alt="From left to right it gets colder. A warm field with a sun, a sea, a colder land, and ice with a penguin. A red line hops from the field up into the air and down to the sea, up again and down to the cold land, and once more down to the ice, where it ends. The arrows up are strong in the warm part and get thinner toward the cold.")
def road(c):
    page(c, FULL, 3.2)
    room(c, 0.2, 1.7, 13.26, 7.9, SKY, None)
    room(c, 0.2, 0.6, 3.7, 1.7, tint(SOIL, 0.55), None)
    room(c, 3.7, 0.6, 7.0, 1.7, WET, None)
    room(c, 7.0, 0.6, 9.9, 1.7, tint(SOIL, 0.7), None)
    room(c, 9.9, 0.6, 13.26, 1.85, "white", "#94A3B8", 0.7)
    sun(c, 1.1, 7.1, 0.38)
    for a in np.linspace(0.6, 3.3, 9):
        c.segment((a, 1.7), (a - 0.06, 2.1), color=LIFE, width=1.3)
        c.segment((a, 1.7), (a + 0.1, 2.0), color=LIFE, width=1.3)
    for p in ((8.6, 5.9), (9.5, 4.9), (10.4, 6.6), (11.2, 5.4), (12.1, 6.3), (12.6, 4.7), (10.6, 3.9), (9.7, 3.3)):
        flake(c, *p, 0.17)
    stops = ((1.9, 1.7), (5.3, 1.7), (8.4, 1.7), (10.75, 1.85))
    for k in range(3):
        (x0, y0), (x1, y1) = stops[k], stops[k + 1]
        high = (6.4, 5.4, 4.4)[k] - y0
        t = np.linspace(0, 1, 60)
        p = [(x0 + 0.12 + (x1 - x0 - 0.24) * s, y0 + (y1 - y0) * s + high * (4 * s * (1 - s)) ** 0.75) for s in t]
        wide = (2.6, 1.7, 0.9)[k]
        c.path(p[:30], color=STUFF, width=wide)
        c.path(p[29:56], color=STUFF, width=1.2, dash="dashed")
        c.arrow(p[55], p[59], color=STUFF, width=1.2)
    dots(c, stops, 3.2)
    penguin(c, 12.3, 1.85, 0.7)
    for x, said in ((1.95, "a warm field"), (5.35, "the sea"), (8.45, "a colder land"), (11.6, "ice")):
        words(c, x, 0.98 if x < 9 else 1.2, said, size=FINE)
    c.arrow((2.6, 0.25), (10.9, 0.25), color=GREY, width=1.0)
    words(c, 2.4, 0.25, "warm", "#B45309", pos="left", size=FINE)
    words(c, 11.1, 0.25, "cold", WATER, pos="right", size=FINE)
    words(c, 3.6, 7.35, "up: easy in the warm, hard in the cold", STUFF, pos="right", size=FINE)


@figure("e2-02-error-heavy-stays", size=(FULL, 3.0), kind="drawing",
        alt="Two pictures. Left, struck out: light dots float high in the air and one heavy dot sinks to the ground beside a person. Right: light dots and heavy dots are mixed at all heights, small arrows push them in all directions, and a wide arrow, the wind, takes them along.")
def error(c):
    page(c, FULL, 3.0)
    for x0, name in ((0.2, "the wrong picture"), (6.93, "what happens")):
        room(c, x0, 0.9, x0 + 6.3, 6.5, SKY, tint(AIR, 0.4))
        ground(c, x0, x0 + 6.3, 1.15, low=0.25)
        words(c, x0 + 3.15, 7.0, name)
    rng = np.random.default_rng(6)
    for _ in range(26):
        p = rng.uniform((0.5, 3.6), (6.2, 6.2))
        c.point(tuple(p), color=AIR, r=1.5)
    for a in (2.4, 3.4, 4.4):
        c.circle((a, 1.38), 0.2, color=STUFF, fill=STUFF)
        c.arrow((a, 3.3), (a, 1.75), color=STUFF, width=1.2)
    person(c, 5.6, 1.15, 1.0)
    c.segment((0.35, 1.05), (6.35, 6.35), color=STUFF, width=2.2)
    c.segment((0.35, 6.35), (6.35, 1.05), color=STUFF, width=2.2)
    for _ in range(44):
        p = rng.uniform((7.2, 1.5), (13.0, 6.2))
        if 3.4 < p[1] < 4.5:
            continue
        c.point(tuple(p), color=AIR, r=1.5)
    for a, b in ((8.0, 2.2), (9.6, 4.9), (11.2, 2.9), (12.3, 5.5), (8.3, 5.6)):
        c.circle((a, b), 0.2, color=STUFF, fill=STUFF)
        for d in (20, 140, 260):
            v = math.radians(d + 40 * a)
            c.arrow((a + 0.75 * math.cos(v), b + 0.75 * math.sin(v)), (a + 0.28 * math.cos(v), b + 0.28 * math.sin(v)), color=INK, width=0.8)
    c.arrow((8.2, 3.75), (12.2, 3.75), color=AIR, width=3.2)
    words(c, 10.2, 4.1, "wind", AIR)
    c.circle((3.3, 0.4), 0.16, color=STUFF, fill=STUFF)
    words(c, 3.6, 0.4, "a heavy molecule", pos="right", size=FINE)
    c.point((8.0, 0.4), color=AIR, r=1.5)
    words(c, 8.25, 0.4, "nitrogen and oxygen", pos="right", size=FINE)


@figure("e2-02-summary-four-constants", size=(FULL, 3.4), kind="map",
        alt="Four rows. K-aw, air over water, 0.00034: a small door to the air that stands open. K-ow, octanol over water, 8.1 million: into the fat, and it stays there. K-oc, organic carbon over water, 151,000: held in the soil, a passenger on dust. Half-life in soil, 22 days to 17 years: time for a long road. Below, an arrow with field, air, ice, sea and penguin.")
def summary(c):
    page(c, FULL, 3.4)
    mant = KAW_DDT * 1e4
    data = ((r"$K_\mathrm{aw}$", "air over water", rf"${mant:.1f}\times 10^{{-4}}$", ("the door to the air", "is small and open"), "air", AIR),
            (r"$K_\mathrm{ow}$", "octanol over water", f"{kow('DDT') / 1e6:.1f} million", ("into the fat,", "and it stays there"), "life", LIFE),
            (r"$K_\mathrm{oc}$", "soil carbon over water", f"{round(koc('DDT'), -3):,.0f} L/kg", ("held in the soil,", "or it rides on dust"), "soil", SOIL),
            (r"$t_{1/2}$", "in soil", "22 days to 17 years", ("time enough", "for a long road"), "clock", COMPUTED))
    for k, (symbol, name, value, said, what, ink) in enumerate(data):
        y = 7.75 - 1.5 * k
        card(c, 0.2, y - 0.66, 13.26, y + 0.66, color=ink, fill=tint(ink, 0.92))
        if what == "clock":
            clock(c, 0.95, y, 0.42)
        else:
            sign(c, what, 0.95, y, 0.42)
        words(c, 1.75, y, symbol, pos="right")
        words(c, 3.0, y, name, pos="right")
        words(c, 6.85, y, value, STUFF, pos="right")
        lines(c, 10.0, y + 0.22, said, pos="right", size=FINE, step=0.44)
    names = ("warm soil", "air", "snow and ice", "sea", "penguin")
    for k, t in enumerate(names):
        x = 1.3 + 2.72 * k
        bubble(c, x - 1.0, 0.75, x + 1.0, 1.55, t)
        if k:
            c.arrow((x - 1.68, 1.15), (x - 1.05, 1.15), color=STUFF, width=1.4)


_ = (cloud, OIL)
