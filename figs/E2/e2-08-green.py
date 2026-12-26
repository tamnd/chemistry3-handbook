"""E2, Chapter 8: the green water. The alga, the shortest board, the deep lake, the two roads, the lakes of the experiments,
the northern Gulf, the map, and the river that came back."""

from _e2_08 import (
    AIR,
    BACK,
    CARBON,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREEN,
    GREY,
    INK,
    LIFE,
    NITROGEN,
    PHOSPHORUS,
    SKY,
    SOIL,
    STUFF,
    WATER,
    WET,
    Plot,
    cloud,
    cross,
    dots,
    drop,
    figure,
    flow,
    house,
    math,
    np,
    page,
    pipe,
    room,
    rows,
    spread,
    sun,
    tint,
    waves,
    words,
)

NEED = 16 * 14.007 / 30.974               # grams of nitrogen for each gram of phosphorus in algae
assert round(NEED, 1) == 7.2


@figure("e2-08-what-an-alga-is-made-of", size=(FULL, 2.9), kind="particles",
        alt="A green cell with many dots in it: 106 black ones, 16 blue ones and one orange one, which is larger. At the right the names: 106 carbon, 16 nitrogen, 1 phosphorus.")
def alga(c):
    page(c, FULL, 2.9)
    c.polygon([(4.3 + 3.85 * math.cos(a), 3.7 + 3.15 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 120)], color=GREEN, fill=tint(GREEN, 0.82), width=2.0, layer=FILL)
    inside, seed = [], spread(210, 0.6, 0.65, 8.0, 6.75, seed=4, far=0.38)
    for x, y in seed:
        if ((x - 4.3) / 3.6) ** 2 + ((y - 3.7) / 2.9) ** 2 < 1 and math.hypot(x - 4.3, y - 3.7) > 0.45:
            inside.append((x, y))
    assert len(inside) >= 122, len(inside)
    inside = inside[:122]
    pick = set(np.random.default_rng(3).choice(122, 16, replace=False).tolist())
    dots(c, [p for k, p in enumerate(inside) if k not in pick], 2.6, CARBON)
    dots(c, [p for k, p in enumerate(inside) if k in pick], 3.6, NITROGEN)
    c.point((4.3, 3.7), color=PHOSPHORUS, r=5.4)
    for y, r, ink, n, name in ((5.3, 2.6, CARBON, "106", "carbon"), (3.9, 3.6, NITROGEN, "16", "nitrogen"), (2.5, 5.4, PHOSPHORUS, "1", "phosphorus")):
        c.point((8.95, y), color=ink, r=r)
        words(c, 10.2, y, rf"\textbf{{{n}}}", ink, pos="left")
        words(c, 10.45, y, name, ink, pos="right")


def barrel(c, x, y, boards, wide=1.12):
    """A barrel that is cut open: its boards from behind, and water as high as the shortest one. boards: (name, height, colour)."""
    low = min(h for _, h, _ in boards)
    for k, (name, h, ink) in enumerate(boards):
        a, b = x + k * wide, x + (k + 1) * wide
        short = h == low
        c.polygon([(a, y), (b, y), (b, y + h), (a, y + h)], fill="#E9D3B4", color=SOIL, width=1.0, layer=FILL)
        c.polygon([(a, y), (b, y), (b, y + low), (a, y + low)], fill="#A9CFE6", color=SOIL, width=0.7, layer=FILL)
        words(c, (a + b) / 2, y + 0.42, rf"\textbf{{{name}}}" if short else name, ink if short else INK)
        if short:
            for u, v in ((0.0, 0.42), (-0.26, 0.2), (0.27, 0.26)):
                drop(c, (a + b) / 2 + u, y + h + v, 0.09)
    end = x + wide * len(boards)
    c.segment((x, y + low), (end, y + low), color=WATER, width=2.2)
    c.path([(x, y + max(boards[0][1], 0)), (x, y - 0.12), (end, y - 0.12), (end, y + boards[-1][1])], color=INK, width=1.6)
    return low


@figure("e2-08-the-short-board", size=(FULL, 2.9), kind="drawing",
        alt="Two barrels cut open, each made of four boards of different length: light, C, N and P. Left: the board P is the shortest, and the water stands as high as it. Right: the board P is longer, now N is the shortest, and the water stands a little higher, at the end of N.")
def boards(c):
    page(c, FULL, 2.9)
    first = [("light", 4.7, INK), ("C", 5.1, INK), ("N", 3.4, NITROGEN), ("P", 2.2, PHOSPHORUS)]
    after = [*first[:3], ("P", 4.3, PHOSPHORUS)]
    barrel(c, 1.0, 1.35, first)
    barrel(c, 8.1, 1.35, after)
    words(c, 3.24, 0.6, "too little phosphorus")
    words(c, 10.34, 0.6, "too little nitrogen")
    c.arrow((5.85, 3.9), (7.75, 3.9), color=GREY, width=1.6)
    words(c, 6.8, 4.75, "more", GREY)
    words(c, 6.8, 4.3, "phosphorus", GREY)
    c.arrow((12.02, 3.55), (12.02, 5.65), color=PHOSPHORUS, width=1.6)


@figure("e2-08-check-limit", size=(FULL, 2.5), kind="particles",
        alt="Three large drops of water, A, B and C, with full dots and rings. A: 40 full dots and 4 rings. B: 40 full dots and 2 rings. C: 32 full dots and 2 rings. The numbers stand below each drop.")
def three_drops(c):
    page(c, FULL, 2.5)
    for k, (name, n, p) in enumerate((("A", 40, 4), ("B", 40, 2), ("C", 32, 2))):
        x, y, r = 2.35 + 4.4 * k, 2.85, 1.62
        drop(c, x, y, r, k=0.86)
        places = [q for q in spread(130, x - r, y - r, x + r, y + r, seed=11 + k, far=0.26) if math.hypot(q[0] - x, q[1] - y) < r - 0.2]
        assert len(places) >= n + p, (name, len(places))
        dots(c, places[p:p + n], 2.8, NITROGEN)
        dots(c, places[:p], 4.2, PHOSPHORUS, hollow=True)
        words(c, x - 1.55, 5.5, rf"\textbf{{{name}}}")
        words(c, x, 0.65, f"{n} N, {p} P")


@figure("e2-08-bloom-and-rot", size=(FULL, 3.4), kind="drawing",
        alt="A lake cut open. Above, a warm layer with light and many green algae, from which oxygen goes up to the air. Below, a dark cold layer with brown dead algae that sink. Between them a broken line, the border. An arrow of oxygen from above is stopped there by a cross. On the ground lies mud.")
def bloom(c):
    page(c, FULL, 3.4)
    room(c, 0.2, 7.35, 13.26, 8.45, SKY, None)
    basin = lambda y: 0.55 + 2.3 * ((7.35 - y) / 6.4) ** 1.6
    side = lambda a, b: [(basin(y), y) for y in np.linspace(a, b, 20)] + [(13.46 - basin(y), y) for y in np.linspace(b, a, 20)]
    c.polygon([(0.2, 0.2), (13.26, 0.2), (13.26, 7.35), (0.2, 7.35)], fill=tint(SOIL, 0.6), color=None, layer=BACK)
    c.polygon(side(7.35, 4.85), fill="#CFE8B4", color=None, layer=FILL)
    c.polygon(side(4.85, 0.95), fill="#8FA9BC", color=None, layer=FILL)
    c.polygon(side(1.4, 0.95), fill="#6B5B4B", color=None, layer=FILL)
    c.path([(basin(y), y) for y in np.linspace(7.35, 0.95, 30)], color=SOIL, width=1.3)
    c.path([(13.46 - basin(y), y) for y in np.linspace(7.35, 0.95, 30)], color=SOIL, width=1.3)
    waves(c, basin(7.35), 13.46 - basin(7.35), 7.35, width=1.6)
    c.segment((basin(4.85), 4.85), (13.46 - basin(4.85), 4.85), color=INK, width=1.2, dash="dashed")
    sun(c, 12.3, 7.95, 0.24)
    for x, y in spread(70, 1.0, 5.1, 12.4, 7.05, seed=5, far=0.33):
        if not (4.1 < x < 9.3 and 5.55 < y < 6.75):
            c.point((x, y), color=GREEN, r=2.4)
    for x, y in spread(16, 3.2, 1.6, 12.2, 4.5, seed=8, far=0.6):
        if not (4.3 < x < 9.1 and 2.2 < y < 3.75) and basin(y) + 0.4 < x < 13.06 - basin(y):
            c.point((x, y), color=SOIL, r=2.4)
            c.arrow((x, y - 0.1), (x, y - 0.42), color=SOIL, width=0.8)
    words(c, 6.7, 6.42, "light and warm", halo=True)
    words(c, 6.7, 5.88, "algae make oxygen", LIFE, halo=True)
    words(c, 6.7, 3.45, "dark and cold", halo=True)
    words(c, 6.7, 2.9, "dead algae rot", SOIL, halo=True)
    words(c, 6.7, 2.35, "and use up the oxygen", STUFF, halo=True)
    c.arrow((2.5, 7.0), (2.5, 8.1), color=STUFF, width=2.0)
    words(c, 2.85, 7.95, "oxygen to the air", STUFF, pos="right")
    c.arrow((10.3, 5.7), (10.3, 4.95), color=STUFF, width=2.0)
    cross(c, 10.3, 4.62, 0.2)
    words(c, 6.7, 1.18, "mud", "white", size=FINE)


def grain(c, x, y, r=0.13):
    """A grain of soil with a dot of phosphate on it."""
    c.circle((x, y), r, color=SOIL, fill="#D9B27C", width=0.8)
    c.point((x + 0.75 * r, y + 0.75 * r), color=PHOSPHORUS, r=2.0)


@figure("e2-08-from-field-to-sea", size=(FULL, 3.3), kind="drawing",
        alt="A slope cut open, from a field at the left down to a lake at the right. Rain falls on the field. Blue dots, nitrate, go down through the ground and then sideways to the lake. Brown grains with an orange dot, phosphate, roll down the slope on the surface. Near the lake stands a town with a pipe that brings both.")
def roads(c):
    page(c, FULL, 3.3)
    room(c, 0.2, 0.2, 13.26, 8.2, SKY, None)
    slope = lambda x: 5.0 - 2.1 * (1 / (1 + math.exp(-(x - 6.4) / 1.1)))
    xs = np.linspace(0.2, 10.3, 60)
    top = [(x, slope(x)) for x in xs]
    c.polygon([(0.2, 0.2), (13.26, 0.2), (13.26, 1.2), (11.0, 1.2), (10.3, slope(10.3)), *top[::-1]], fill="#DCC3A1", color=None, layer=FILL)
    c.polygon([(0.2, 0.2), (13.26, 0.2), (13.26, 1.2), (11.0, 1.2), (10.75, 1.8), (6.5, 1.75), (0.2, 2.2)], fill="#A9C4D6", color=None, layer=FILL)
    c.polygon([(10.42, 2.62), (11.0, 1.2), (13.26, 1.2), (13.26, 2.62)], fill=WET, color=None, layer=FILL)
    c.path([*top, (11.0, 1.2), (13.26, 1.2)], color=SOIL, width=1.4)
    waves(c, 10.42, 13.26, 2.62, width=1.5)
    for x in np.arange(0.6, 4.4, 0.42):
        c.path([(x, slope(x)), (x, slope(x) + 0.5)], color=LIFE, width=1.4)
        c.path([(x - 0.13, slope(x) + 0.55), (x, slope(x) + 0.25), (x + 0.13, slope(x) + 0.55)], color=LIFE, width=1.2)
    cloud(c, 2.4, 7.5, 0.62, AIR)
    for x, y in ((1.75, 6.55), (2.3, 6.3), (2.85, 6.6), (3.3, 6.25), (1.3, 6.2)):
        c.segment((x, y), (x - 0.1, y - 0.35), color=WATER, width=1.4)
    for x, y in ((1.1, 4.45), (1.5, 3.95), (1.25, 3.4), (1.7, 2.9), (2.1, 2.35)):
        c.point((x, y), color=NITROGEN, r=2.8)
    c.arrow((0.75, 4.55), (0.75, 2.45), color=NITROGEN, width=1.6)
    for x in np.linspace(2.9, 9.9, 9):
        c.point((x, 1.35 + 0.12 * math.sin(3 * x)), color=NITROGEN, r=2.8)
    c.arrow((3.0, 0.9), (10.9, 0.9), color=NITROGEN, width=1.6)
    words(c, 5.0, 2.45, "nitrate, dissolved in the water", NITROGEN)
    for x in np.linspace(4.9, 8.0, 7):
        grain(c, x, slope(x) + 0.17)
    c.arrow((5.2, 4.98), (7.1, 4.14), color=PHOSPHORUS, width=1.6)
    words(c, 5.6, 5.75, "phosphate on grains of soil,", PHOSPHORUS, pos="right")
    words(c, 5.6, 5.28, "with the mud of a storm", PHOSPHORUS, pos="right")
    words(c, 1.1, 0.55, "ground water", GREY, pos="right", size=FINE)
    for x, h in ((8.95, 0.5), (9.75, 0.62)):
        house(c, x, slope(x), 0.66, h, chimney=False)
    c.polygon([(9.4, 2.62), (10.75, 2.2), (10.75, 2.0), (9.4, 2.42)], fill="#9CA3AF", color=INK, width=0.9)
    for x, y in ((10.95, 1.95), (11.2, 1.72), (11.5, 1.98)):
        c.point((x, y), color=NITROGEN, r=2.8)
    for x, y in ((11.1, 2.2), (11.45, 2.3), (11.75, 1.7)):
        c.point((x, y), color=PHOSPHORUS, r=2.8)
    words(c, 9.35, 4.15, "a town with a pipe: both", pos="right")
    words(c, 12.45, 2.2, "the lake", WATER)


@figure("e2-08-lake-with-a-curtain", size=(FULL, 3.0), kind="drawing",
        alt="A lake seen from above, with two basins and a narrow place between them. A thick line, the curtain, closes the narrow place. The left basin is blue: nitrogen and carbon. The right basin is green: nitrogen, carbon and phosphorus.")
def curtain(c):
    page(c, FULL, 3.0)
    room(c, 0.2, 0.2, 13.26, 7.4, "#E6EDD8", None)
    share = lambda x: math.sin(math.pi * min(max((x - 0.9) / 11.66, 0), 1)) ** 0.5
    wide = lambda x: 2.45 * share(x) * (1 - 0.8 * math.exp(-(((x - 6.73) / 1.5) ** 2))) * (1 + 0.06 * math.sin(2.3 * x))

    def basin(a, b, fill):
        xs = a + (b - a) * (1 - np.cos(np.linspace(0, math.pi, 120))) / 2
        up = [(x, 3.8 + wide(x) + 0.15 * share(x) * math.sin(1.7 * x)) for x in xs]
        low = [(x, 3.8 - 0.95 * wide(x) + 0.15 * share(x) * math.sin(2.1 * x + 1)) for x in xs]
        c.polygon(up + low[::-1], fill=fill, color=None, layer=FILL)
        c.path(up, color=WATER, width=1.4)
        c.path(low, color=WATER, width=1.4)
    basin(0.9, 6.73, "#BFDDEE")
    basin(6.73, 12.56, "#A9D06B")
    c.segment((6.73, 3.2), (6.73, 4.6), color=INK, width=4.0)
    words(c, 6.73, 6.35, "the curtain")
    c.segment((6.73, 6.1), (6.73, 4.68), color="muted", width=0.8)
    words(c, 3.8, 4.2, "nitrogen and carbon")
    words(c, 3.8, 3.6, "stayed clear", WATER)
    words(c, 9.65, 4.5, "nitrogen, carbon")
    words(c, 9.65, 3.95, r"\textbf{and phosphorus}", PHOSPHORUS)
    words(c, 9.65, 3.35, "turned green", LIFE)


def steps(data, name):
    """The points of a line in steps, one step for each time in the table."""
    x, y = [], []
    for r in data:
        x += [int(r["from"]) - 0.5, int(r["to"]) + 0.5]
        y += [float(r[name])] * 2
    return x, y


@figure("e2-08-three-views-of-37-years", size=(FULL, 3.6), kind="three-views",
        alt="Two graphs under each other with the same years, 1969 to 2005. Above: nitrogen starts at 249, rises to 308, falls to 110 in 1975 and to zero in 1990. Phosphorus stays near 24 kilograms a year. Below: the ratio of the two starts at 12, falls to about 5 in 1975 and to 0 in 1990. A broken line marks 7.2.")
def years(c):
    page(c, FULL, 3.6)
    data = rows("E2/lake-227/extract/fertilizer.csv")
    ratio = [float(r["nitrogen_kg_per_year"]) / float(r["phosphorus_kg_per_year"]) for r in data]
    assert [round(v, 1) for v in ratio] == [12.0, 12.4, 4.7, 5.6, 4.7, 0, 0, 0]
    p = Plot(c, (1.5, 5.0, 13.0, 8.4), (1968, 2006), (0, 350))
    p.axes((), (0, 100, 200, 300), "", "put into the lake, kg in a year")
    p.points(*steps(data, "nitrogen_kg_per_year"), NITROGEN, 2.0)
    p.points(*steps(data, "phosphorus_kg_per_year"), PHOSPHORUS, 2.0)
    p.text(1976, 290, "nitrogen", NITROGEN, pos="right")
    p.text(1992, 62, "phosphorus", PHOSPHORUS, pos="right")
    q = Plot(c, (1.5, 1.25, 13.0, 4.05), (1968, 2006), (0, 14))
    q.axes(range(1970, 2006, 5), (0, 5, 10), "year", "nitrogen to phosphorus, by mass", fx="{:.0f}")
    q.level(NEED, color=GREY)
    q.text(2005.6, NEED + 1.3, "what algae need: 7.2", GREY, pos="left")
    x, y = [], []
    for r, v in zip(data, ratio, strict=True):
        x += [int(r["from"]) - 0.5, int(r["to"]) + 0.5]
        y += [v, v]
    q.points(x, y, INK, 2.0)


@figure("e2-08-area-each-summer", size=(FULL, 2.9), kind="graph",
        alt="Bars for each summer from 1985 to 2025, in thousand square kilometres. Most lie between 5 and 20. The largest, 22.7, belongs to 2017, the smallest, 0.04, to 1988. 1989 and 2016 are empty. A broken line at 5 is the goal.")
def gulf(c):
    page(c, FULL, 2.9)
    data = {int(r["year"]): float(r["area_km2"]) / 1000 for r in rows("E2/gulf-low-oxygen/extract/area.csv") if r["area_km2"]}
    assert max(data, key=data.get) == 2017 and set(range(1985, 2026)) - set(data) == {1989, 2016}
    p = Plot(c, (1.4, 1.25, 13.0, 6.65), (1984, 2026), (0, 25))
    p.axes(range(1985, 2026, 5), range(0, 26, 5), "summer of the year", r"thousand $\mathrm{km^2}$", fx="{:.0f}")
    for y, v in data.items():
        a, b = p.at(y - 0.36, 0), p.at(y + 0.36, v)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(STUFF, 0.35), color=None)
    for y in (1989, 2016):
        p.text(y, 1.0, "?", GREY)
    p.level(5, color=INK, width=1.3)
    p.text(1984.4, 23.6, "broken line: the goal, 5", pos="right")


def cut(ring, limit, sign):
    """The part of a closed ring whose latitude is at most (sign 1) or at least (sign -1) the limit."""
    out = []
    for p, q in zip(ring, ring[1:] + ring[:1], strict=True):
        a, b = sign * (limit - p[1]), sign * (limit - q[1])
        if a >= 0:
            out.append(p)
        if a * b < 0:
            t = a / (a - b)
            out.append((p[0] + t * (q[0] - p[0]), limit))
    return out


PLACES = (("Baltic Sea", 19.5, 57.5, 0.12, 0.42, "right"), ("Black Sea", 30.5, 45, 0.25, 0.0, "right"), ("northern Gulf", -91, 28.7, -0.2, -0.35, "center"),
          ("Chesapeake Bay", -76.2, 38, 0.22, 0.05, "right"), ("Osaka Bay", 135.2, 34.5, 0.1, -0.42, "center"), ("Bolinao", 119.9, 16.4, 0.22, 0.0, "right"),
          ("Thames", 0.5, 51.5, -0.22, 0.02, "left"))


@figure("e2-08-dead-zones-map", size=(FULL, 2.9), kind="map",
        alt="A map of the land of the world as an outline. Seven marks with names: northern Gulf, Chesapeake Bay, Baltic Sea, Black Sea, Osaka Bay and Bolinao in the Philippines as rings, and the Thames as a full dot.")
def world(c):
    page(c, FULL, 2.9)
    west, east, south, north = -128, 160, -38, 72
    x0, y0, w, stretch = 0.25, 0.25, 12.96, 1.38
    k = w / (east - west)
    at = lambda lon, lat: (x0 + k * (lon - west), y0 + k * stretch * (lat - south))
    h = k * stretch * (north - south)
    rings = {}
    for r in rows("F4/land-outline/extract/land.csv"):
        rings.setdefault(r["ring"], []).append((float(r["lon"]), float(r["lat"])))
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], fill="#F1F7FB", color=None, layer=BACK)
    for ring in rings.values():
        ring = cut(cut(ring[:-1], north, 1), south, -1)
        ring = [(min(max(u, west), east), v) for u, v in ring]
        if len(ring) > 2 and max(u for u, _ in ring) > west and min(u for u, _ in ring) < east:
            c.polygon([at(*q) for q in ring], fill="#DEDACE", color="muted", width=0.4, layer=BACK)
    c.path([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], closed=True, color="muted", width=0.7)
    for name, lon, lat, dx, dy, side in PLACES:
        u, v = at(lon, lat)
        good = name == "Thames"
        c.point((u, v), color=LIFE if good else STUFF, r=4.2, hollow=not good)
        words(c, u + dx, v + dy, name, LIFE if good else STUFF, pos=side, halo=True)


@figure("e2-08-a-river-comes-back", size=(FULL, 2.9), kind="graph",
        alt="Dots for each year from 1965 to 2022: the oxygen of the Delaware in summer. Until 1981 all but three lie at or below 1 milligram in a litre. Then they rise, cross the broken line at 3.5 about 1990, and stay near 5 from 1995 on. The largest value is 6.4 in 2018.")
def delaware(c):
    page(c, FULL, 2.9)
    data = [(int(r["year"]), float(r["median_oxygen_mg_per_L"])) for r in rows("E2/delaware-oxygen/extract/july-and-august.csv")]
    assert len(data) == 58 and max(data, key=lambda r: r[1]) == (2018, 6.4)
    assert sum(v > 1.0 for y, v in data if y <= 1981) == 3
    p = Plot(c, (1.4, 1.25, 13.0, 6.65), (1964, 2023), (0, 8))
    p.axes(range(1965, 2024, 5), range(0, 9, 2), "year", "oxygen in July and August, mg/L", fx="{:.0f}")
    p.level(3.5, color=GREY)
    p.text(2022.6, 2.95, "the least that the rule asks for: 3.5", GREY, pos="left")
    x, y = [r[0] for r in data], [r[1] for r in data]
    p.points(x, y, tint(COMPUTED, 0.5), 0.9)
    p.dots(x, y, 2.5, COMPUTED)
