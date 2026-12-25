"""E2, Chapter 12: the pictures with numbers. The ways of the waste, the gas of a closed landfill, the plumes, the fronts, the tail and the wall."""

from _e2_12 import (
    BACK,
    BLUE,
    COMPUTED,
    DDT,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    IRON,
    LIFE,
    SLOWER,
    SOIL,
    SPEED,
    STUFF,
    WATER,
    Ladder,
    Plot,
    arrow,
    card,
    figure,
    house,
    math,
    np,
    page,
    plume,
    powers,
    room,
    rows,
    tint,
    words,
)


@figure("e2-12-where-waste-goes", size=(FULL, 2.3), kind="graph",
        alt="Two bars of the same length. 1960: 94 percent buried, 6 percent recycled. 2018: 50.0 percent buried, 11.8 burnt, 23.6 recycled, 8.5 compost, 6.1 food in other ways.")
def ways(c):
    page(c, FULL, 2.3)
    x0, x1 = 1.35, 13.2
    inks = {"buried": SOIL, "burnt": "#C2410C", "recycled": COMPUTED, "compost": LIFE, "food": "#A16207"}
    new = [("buried", 50.0), ("burnt", 11.8), ("recycled", 23.6), ("compost", 8.5), ("food", 6.1)]
    assert abs(sum(v for _, v in new) - 100) < 0.01
    for y, year, parts in ((3.85, "1960", [("buried", 93.6), ("recycled", 6.4)]), (1.15, "2018", new)):
        words(c, 0.1, y + 0.55, rf"\textbf{{{year}}}", pos="right")
        x = x0
        for name, v in parts:
            w = v / 100 * (x1 - x0)
            c.polygon([(x, y), (x + w, y), (x + w, y + 1.1), (x, y + 1.1)], fill=tint(inks[name], 0.45), color="white", width=1.2, layer=FILL)
            words(c, x + w / 2, y + 0.55, f"{v:.1f}" if year == "2018" else f"{v:.0f}")
            if year == "2018":
                words(c, x + w / 2 + {"compost": -0.2, "food": 0.12}.get(name, 0), y - 0.3, name, size=FINE)
            elif name == "buried":
                words(c, x + w / 2, y - 0.3, "buried", size=FINE)
            else:
                words(c, x1, y - 0.3, "recycled", size=FINE, pos="left")
            x += w


@figure("e2-12-after-it-is-closed", size=(FULL, 2.6), kind="graph",
        alt="Gas of a landfill against years since the beginning, from 0 to 100. Both curves rise for 20 years until the landfill is closed, and then fall. The wet one is higher at the end of filling and falls faster. A grey field covers the 30 years after closing. At its end the wet landfill still has 30 percent of its highest rate and the dry one 55.")
def closed(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.6, 1.15, 13.0, 5.9), (0, 100), (0, 0.65))
    p.axes(range(0, 101, 20), (0, 0.2, 0.4, 0.6), "years since the first lorry", "gas in a year, as a share of the most that could be")
    p.room(20, 50, GREY, 0.8)
    for k, ink, name, x, dy in ((0.04, WATER, "wet, 4 percent a year", 26, 0.09), (0.02, SOIL, "dry, 2 percent a year", 56, 0.05)):
        f = lambda t, k=k: np.where(t < 20, 1 - np.exp(-k * t), (1 - math.exp(-20 * k)) * np.exp(-k * (t - 20)))
        p.curve(f, color=ink, width=1.8)
        p.dots([50], [float(f(np.array(50.0)))], r=2.2, color=ink)
        p.text(x, float(f(np.array(float(x)))) + dy, name, ink, pos="right", size=FINE)
    assert round(math.exp(-1.2), 2) == 0.30 and round(math.exp(-0.6), 2) == 0.55
    p.upright(20, color=INK)
    p.text(19, 0.61, "closed", pos="left", size=FINE)
    p.text(35, 0.03, "30 years of care", GREY, size=FINE)


@figure("e2-12-plume-in-years", size=(FULL, 3.1), kind="map",
        alt="Three strips of the same scale, seen from above, each with the source at the left. After 1 year the water has gone 53 metres and the solvent 33. After 10 years it is 0.53 and 0.32 kilometres. After 50 years it is 2.6 and 1.6 kilometres. A village lies at 2 kilometres.")
def years(c):
    page(c, FULL, 3.1)
    x0, x1 = 1.9, 13.2
    X = lambda m: x0 + m / 2800 * (x1 - x0)
    for y, t, a, b in ((6.25, 1, "53 m", "33 m"), (4.15, 10, "0.53 km", "0.32 km"), (2.05, 50, "2.6 km", "1.6 km")):
        room(c, x0 - 0.3, y - 0.72, x1, y + 0.72, "#F3EFE2", None)
        w, s = SPEED * t, SPEED * t / SLOWER
        wide = 0.16 + 0.8 * math.sqrt(t / 50)
        plume(c, X(0), y, X(w) - X(0), wide * 1.25, BLUE, 0.5)
        plume(c, X(0), y, X(s) - X(0), wide * 0.85, STUFF, 0.45)
        c.point((X(0), y), color=INK, r=2.6)
        words(c, 0.1, y, rf"\textbf{{{t} year{'s' if t > 1 else ''}}}", pos="right")
        words(c, X(w) + (0.15 if t < 50 else -0.7), y + (0.2 if t < 50 else 0), a, WATER, pos="right" if t < 50 else "left", size=FINE)
        words(c, X(s) - 0.7 if t == 50 else X(w) + 0.15, y - (0.2 if t < 50 else 0), b, STUFF, pos="left" if t == 50 else "right", size=FINE)
        for dx, dy in ((0, 0.42), (0.35, -0.55), (-0.2, -0.55)):
            c.polygon([(X(2000) + dx - 0.09, y + dy - 0.09), (X(2000) + dx + 0.09, y + dy - 0.09), (X(2000) + dx + 0.09, y + dy + 0.09), (X(2000) + dx - 0.09, y + dy + 0.09)], fill="#9CA3AF", color=INK, width=0.6)
        if t == 1:
            words(c, X(2000) + 0.7, y - 0.45, "village", size=FINE, pos="right")
    c.segment((X(0), 0.75), (X(2500), 0.75), color=INK, width=0.8)
    for m in (0, 500, 1000, 1500, 2000, 2500):
        c.segment((X(m), 0.66), (X(m), 0.84), color=INK, width=0.8)
        words(c, X(m), 0.33, f"{m / 1000:g} km" if m == 2500 else f"{m / 1000:g}", size=FINE)


def slope_lines(c, x0, x1, y0, y1, heights, bend=0.35):
    """Lines of equal height of the water table, a little bent, with their numbers. Gives their places."""
    xs = np.linspace(x0 + 0.7, x1 - 0.7, len(heights))
    for x, h in zip(xs, heights, strict=True):
        t = np.linspace(y0, y1, 40)
        c.path([(x + bend * math.sin((v - y0) / (y1 - y0) * math.pi), v) for v in t], color=WATER, width=0.8)
        words(c, x, y1 + 0.28, f"{h}", WATER, size=FINE)
    return xs


@figure("e2-12-check-plume", size=(FULL, 2.6), kind="map",
        alt="A map with five lines of equal height of the water table, 45, 44, 43, 42 and 41 metres from left to right. The source is a dot between 45 and 44. Well B lies to the left of the source, before the line of 45. Well A lies to the right on the same height as the source. Well C with a village lies further to the right and further down on the map.")
def which_well(c):
    page(c, FULL, 2.6)
    room(c, 0.2, 0.3, 13.2, 5.45, "#F3EFE2", GREY)
    slope_lines(c, 0.9, 13.0, 0.3, 5.45, (45, 44, 43, 42, 41))
    words(c, 13.2, 6.35, "height of the water table in metres", WATER, pos="left", size=FINE)
    c.point((3.6, 3.3), color=STUFF, r=4.0)
    words(c, 3.6, 2.75, "source", STUFF)
    for x, y, n in ((0.95, 3.6, "B"), (8.3, 3.35, "A"), (11.2, 1.15, "C")):
        c.point((x, y), color=INK, r=3.6, hollow=True)
        words(c, x, y + 0.42, rf"\textbf{{{n}}}")
    for dx, dy in ((0.65, 0.0), (1.05, 0.35), (1.1, -0.35)):
        house(c, 11.2 + dx, 1.0 + dy, 0.34, 0.24, chimney=False)


@figure("e2-12-problem-two-wells", size=(FULL, 2.7), kind="map",
        alt="A map. The old works lies at the left, and a red plume goes from it to the right along the arrow of the ground water. In its way lies the village with its well, 600 metres from the works. A farm with a well lies below, beside the plume. A school lies above and to the left of the works, up the slope.")
def two_wells(c):
    page(c, FULL, 2.7)
    room(c, 0.2, 0.3, 13.2, 6.5, "#F3EFE2", GREY)
    plume(c, 3.9, 3.6, 5.0, 1.35)
    c.polygon([(2.9, 3.1), (4.0, 3.1), (4.0, 4.1), (2.9, 4.1)], fill="#D1D5DB", color=INK, width=1.0)
    words(c, 3.45, 2.75, "old works", size=FINE)
    for x, y, n, side in ((11.0, 3.6, "well of the village", 0), (7.6, 1.3, "well of the farm", 0)):
        c.point((x, y), color=WATER, r=4.0)
        words(c, x, y - 0.42, n, size=FINE)
    for dx, dy in ((0.8, 0.1), (1.3, 0.55), (0.7, 0.75), (1.55, -0.15)):
        house(c, 11.0 + dx, 3.6 + dy, 0.4, 0.28, chimney=False)
    house(c, 8.6, 1.35, 0.6, 0.4, chimney=False)
    house(c, 1.3, 4.9, 0.95, 0.5, chimney=False)
    words(c, 1.3, 4.6, "school", size=FINE)
    arrow(c, (6.0, 5.55), (9.4, 5.55), WATER, 1.8)
    words(c, 7.7, 5.95, "way of the ground water", WATER, size=FINE)
    c.segment((3.45, 0.75), (3.45 + 7.55 / 6, 0.75), color=INK, width=1.2)
    words(c, 3.45 + 7.55 / 6 + 0.15, 0.75, "100 m", size=FINE, pos="right")


@figure("e2-12-three-fronts", size=(FULL, 2.6), kind="graph",
        alt="Concentration against distance from the leak after one year, from 0 to 80 metres. The curve of the salt falls from one to zero around 53 metres, the one of the solvent around 33 metres, and DDT stays as a thin line at zero.")
def fronts(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.6, 1.15, 13.0, 5.6), (0, 80), (0, 1.12))
    p.axes(range(0, 81, 20), (0, 0.5, 1), "metres from the leak, after one year", "share of the concentration at the leak")
    erfc = np.vectorize(math.erfc)
    for r, ink in ((1.0, WATER), (SLOWER, STUFF)):
        m = SPEED / r
        p.curve(lambda x, m=m: 0.5 * erfc((x - m) / (2 * math.sqrt(0.6 * m))), color=ink, width=1.9)
        p.upright(m, 0, 0.5, ink, 0.9)
    m = SPEED / DDT
    assert abs(m - 0.00284) < 0.0001
    c.segment(p.at(0.35, 0), p.at(0.35, 1.0), color=SOIL, width=2.6)
    p.show("DDT, 3 mm", (3.0, 0.62), 0.5, 0.62, pos="right", size=FINE, color=SOIL)
    p.text(33.6, 0.12, "33 m", STUFF, pos="right", size=FINE)
    p.text(53.8, 0.12, "53 m", WATER, pos="right", size=FINE)
    p.text(24, 1.07, "solvent", STUFF, size=FINE)
    p.text(48, 1.07, "salt, as fast as the water", WATER, size=FINE)


@figure("e2-12-pump-and-wait", size=(FULL, 2.7), kind="graph",
        alt="Concentration at a pumped well against years of pumping, on a scale of powers of ten from 0.1 to 1000 micrograms per litre. A dashed straight line falls below 0.1 after about three and a half years. The full line follows it for about a year, bends, and is still above 1 after ten years. A level line marks the limit of 5.")
def tail(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.75, 1.15, 13.0, 6.0), (0, 10), (-1, 3.1))
    p.axes(range(0, 11, 2), (), "years of pumping", "µg/L at the well")
    powers(p, -1, 3)
    fast, slow = 3 / 12, 48 / 12
    t = np.linspace(0, 10, 500)
    y = 980 * 0.5 ** (t / fast) + 20 * 0.5 ** (t / slow)
    p.points(t, np.log10(y), STUFF, 2.0)
    cut = t[np.log10(1000) - t / fast * math.log10(2) > -1]
    p.points(cut, 3 - cut / fast * math.log10(2), GREY, 1.3, "dashed")
    p.level(math.log10(5), color=INK, width=0.9)
    p.text(9.95, math.log10(5) + 0.2, "limit, 5", pos="left", size=FINE)
    p.text(1.6, 2.55, "falls fast: the water between the grains", pos="right", size=FINE)
    p.text(3.1, 1.45, "the tail: grains, drops, clay", STUFF, pos="right", size=FINE)
    p.text(3.35, -0.62, "a stirred pot", GREY, pos="right", size=FINE)
    assert 7.9 < slow * math.log2(20 / 5) < 8.1


@figure("e2-12-thickness-of-the-wall", size=(FULL, 2.6), kind="graph",
        alt="Share of the solvent that is left against the way through the iron, from 0 to 14 centimetres. The curve halves every 1.2 centimetres: 50, 25, 12.5 percent. At 12 centimetres, the thickness of the wall, one thousandth is left.")
def thick(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.6, 1.15, 13.0, 5.8), (0, 14), (0, 105))
    p.axes(range(0, 15, 2), (0, 25, 50, 75, 100), "centimetres of iron", "percent that is left")
    p.room(0, 12, IRON, 0.85)
    half = 2 * 0.6
    p.curve(lambda x: 100 * 0.5 ** (x / half), color=STUFF, width=2.0)
    for k in range(1, 5):
        p.dots([k * half], [100 * 0.5**k], r=2.2, color=STUFF)
        p.upright(k * half, 0, 100 * 0.5**k, STUFF, 0.7)
    for k, t in ((1, "50 after 2 hours"), (2, "25 after 4 hours"), (3, "12.5 after 6 hours")):
        p.text(k * half + 0.25, 100 * 0.5**k + 4, t, pos="right", size=FINE)
    p.text(6.0, 97, "the wall, 12 cm", IRON)
    p.show("one thousandth, after 20 hours", (11.7, 28), 12, 1.5, pos="left", size=FINE)


@figure("e2-12-half-lives-on-iron", size=(FULL, 3.5), kind="graph",
        alt="Half-lives of thirteen solvents beside iron on a scale of powers of ten from 0.01 to 100 hours, sorted from fast to slow. The six fastest, with three or more halogen atoms on methane or ethane, are below 0.1 hours. Tetrachloroethene is at 0.28, trichloroethene at 0.67, trichloromethane at 1.49, 1,1-dichloroethene at 5.5, trans-1,2-dichloroethene at 6.4, vinyl chloride at 12.6 and cis-1,2-dichloroethene at 19.7.")
def iron(c):
    page(c, FULL, 3.5)
    data = rows("E2/iron-half-lives/extract/half-lives.csv")
    a = Ladder(c, 5.3, 13.0, 1.0, -2, 2)
    a.axis(label="half-life in hours", top=8.0)
    names = {"trans-1,2-dichloroethene": r"\textit{trans}-1,2-dichloroethene", "cis-1,2-dichloroethene": r"\textit{cis}-1,2-dichloroethene", "chloroethene": "vinyl chloride"}
    ink = {"ethene": STUFF, "ethane": COMPUTED, "methane": SOIL}
    data.sort(key=lambda r: float(r["half_life_hours"]))
    assert len(data) == 13
    for k, r in enumerate(data):
        y, v, kind = 7.75 - 0.53 * k, float(r["half_life_hours"]), r["kind"]
        words(c, 5.1, y, names.get(r["solvent"], r["solvent"]), pos="left", size=FINE)
        x = a.x(v)
        c.segment((5.3, y), (x, y), color=tint(ink[kind], 0.6), width=0.8, layer=BACK)
        if kind == "ethene":
            c.circle((x, y), 0.12, color=ink[kind], fill=ink[kind], width=0.8)
        elif kind == "ethane":
            c.polygon([(x - 0.11, y - 0.11), (x + 0.11, y - 0.11), (x + 0.11, y + 0.11), (x - 0.11, y + 0.11)], fill=ink[kind], color=ink[kind], width=0.8)
        else:
            c.polygon([(x - 0.14, y - 0.11), (x + 0.14, y - 0.11), (x, y + 0.15)], fill=ink[kind], color=ink[kind], width=0.8)
        words(c, x + 0.25, y, f"{v:g}", size=FINE, pos="right")
    card(c, 10.0, 5.95, 13.2, 8.0)
    for y, kind, t in ((7.6, "ethene", "ethenes"), (7.0, "ethane", "ethanes"), (6.4, "methane", "methanes")):
        x = 10.45
        if kind == "ethene":
            c.circle((x, y), 0.12, color=ink[kind], fill=ink[kind], width=0.8)
        elif kind == "ethane":
            c.polygon([(x - 0.11, y - 0.11), (x + 0.11, y - 0.11), (x + 0.11, y + 0.11), (x - 0.11, y + 0.11)], fill=ink[kind], color=ink[kind], width=0.8)
        else:
            c.polygon([(x - 0.14, y - 0.11), (x + 0.14, y - 0.11), (x, y + 0.15)], fill=ink[kind], color=ink[kind], width=0.8)
        words(c, x + 0.35, y, t, size=FINE, pos="right")


@figure("e2-12-fifteen-years-later", size=(FULL, 2.2), kind="graph",
        alt="Two bars on a scale of powers of ten from 0.1 to 10,000 micrograms per litre. In front of the wall: from 150 to 2309. In the wall and in the wells directly behind it: from 0.25 to 165. A dashed line at 5 is the limit for drinking water, and it cuts the lower bar.")
def old_wall(c):
    page(c, FULL, 2.2)
    a = Ladder(c, 3.6, 13.0, 1.2, -1, 4)
    a.axis(label="trichloroethene in µg/L", top=4.9, plain=False)
    for y, lo, hi, name, ink in ((3.75, 150, 2309, ["in front of", "the wall"], STUFF), (2.15, 0.25, 165, ["in the wall and", "right behind it"], COMPUTED)):
        c.polygon([(a.x(lo), y - 0.32), (a.x(hi), y - 0.32), (a.x(hi), y + 0.32), (a.x(lo), y + 0.32)], fill=tint(ink, 0.5), color=ink, width=1.0, layer=FILL)
        for k, t in enumerate(name):
            words(c, 0.1, y + 0.22 - 0.44 * k, t, pos="right")
        words(c, a.x(lo) - 0.12, y, f"{lo:g}", size=FINE, pos="left")
        words(c, a.x(hi) + 0.12, y, f"{hi:g}", size=FINE, pos="right")
    c.segment((a.x(5), 1.2), (a.x(5), 4.9), color=INK, width=1.2, dash="dashed")
    words(c, a.x(5), 5.2, "limit for drinking water, 5", size=FINE)


@figure("e2-12-check-wall", size=(FULL, 2.6), kind="graph",
        alt="Share that is left, on a scale of powers of ten from 1 to one ten-thousandth, against the way through a wall of 12 centimetres. A straight line for the slow water falls to one thousandth at the end of the wall. A question mark stands beside the line at the end of the wall.")
def check_wall(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.75, 1.15, 13.0, 5.8), (0, 14), (-4, 0.1))
    p.axes(range(0, 15, 2), (), "centimetres of iron", "share that is left")
    powers(p, -4, 0)
    p.room(0, 12, IRON, 0.87)
    x = np.linspace(0, 12, 50)
    p.points(x, -x / 1.2 * math.log10(2), STUFF, 2.0)
    p.dots([12], [-10 * math.log10(2)], r=2.6, color=STUFF)
    p.text(6.6, -2.35, "slow water, 6 mm in an hour", STUFF, pos="left", size=FINE)
    p.text(12.9, -1.4, r"\Large\textbf{?}", STUFF)
    p.text(9.0, -0.55, "fast water, 12 mm in an hour", size=FINE)


