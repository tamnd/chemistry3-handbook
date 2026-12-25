"""E2, Chapter 8: the oxygen in water. The pond, the two litres, the three views, the warmth, the day and the night, the lab."""

from datetime import datetime

from _e2_08 import (
    AIR,
    BLUE,
    FILL,
    FINE,
    FULL,
    GREEN,
    GREY,
    INK,
    LIFE,
    S20,
    SKY,
    SOIL,
    STUFF,
    WATER,
    WET,
    Plot,
    card,
    ch,
    clock,
    cloud,
    dots,
    dotted,
    figure,
    ground,
    math,
    np,
    page,
    reed,
    room,
    rows,
    spread,
    sun,
    swimmer,
    tint,
    waves,
    words,
)

NIGHT = "#64748B"


@figure("e2-08-opening-pond-at-dawn", size=(FULL, 2.9), kind="drawing",
        alt="A pond early in the morning, cut from the side, with reeds on both banks and a low sun. The water is green and quite still. Five fish hang under the surface with their mouths up. Three large fish lie dead on the water. A clock shows six.")
def pond(c):
    page(c, FULL, 2.9)
    room(c, 0.2, 0.3, 13.26, 7.1, "#FBE9D7", None)
    c.polygon([(0.2, 4.9), (2.4, 5.35), (5.0, 5.0), (8.0, 5.45), (11.0, 5.05), (13.26, 5.4), (13.26, 3.9), (0.2, 3.9)], fill="#C9D3C0", color=None, layer=FILL)
    sun(c, 4.0, 5.5, 0.36)
    bed = [(1.9, 4.15), (2.5, 3.0), (3.6, 1.7), (5.4, 1.05), (8.4, 1.0), (10.2, 1.6), (11.3, 2.9), (11.8, 4.15)]
    c.polygon([(1.98, 4.0), *bed[1:-1], (11.75, 4.0)], fill=tint(GREEN, 0.62), color=None, layer=FILL)
    c.polygon([(0.2, 4.4), (1.4, 4.4), *bed, (12.2, 4.4), (13.26, 4.4), (13.26, 0.3), (0.2, 0.3)], fill=tint(SOIL, 0.6), color=None, layer=FILL)
    c.path([(0.2, 4.4), (1.4, 4.4), *bed, (12.2, 4.4), (13.26, 4.4)], color=SOIL, width=1.4)
    c.segment((1.98, 4.0), (11.75, 4.0), color=WATER, width=1.3)
    for x, h in ((0.6, 1.7), (1.0, 1.3), (1.45, 1.9), (12.3, 1.8), (12.75, 1.4)):
        reed(c, x, 4.4, h)
    for x, s, flip in ((3.1, 0.33, False), (4.8, 0.3, True), (6.35, 0.35, False), (8.6, 0.3, False), (10.2, 0.32, True)):
        swimmer(c, x, 3.94 - 0.92 * s, s, 60 if flip else -60, "#475569", right=flip)
        for k in (-0.35, 0.35):
            c.segment((x + (0.5 if flip else -0.5) * s + 0.55 * k, 4.05), (x + (0.5 if flip else -0.5) * s + 1.05 * k, 4.13), color=WATER, width=0.8)
    for x, s, flip in ((3.95, 0.52, False), (7.5, 0.6, True), (9.4, 0.46, False)):
        swimmer(c, x, 4.02, s, 0, "#94A3B8", dead=True, right=flip)
    for p in spread(60, 3.6, 1.6, 10.2, 2.9, 5, 0.3):
        c.point(tuple(p), color=GREEN, r=1.0)
    clock(c, 10.9, 6.1, 0.62, (90, -90))
    words(c, 10.05, 6.1, "six in the morning", pos="left")
    words(c, 6.85, 2.25, "Where is the oxygen?", halo=True)


@figure("e2-08-air-and-water-litre", size=(FULL, 2.95), kind="particles",
        alt="Two squares of the same size, each one the front of a litre. The left one, air, is crowded with 279 red dots. The right one, water, has 9 red dots.")
def litres(c):
    page(c, FULL, 2.95)
    in_air = round(31.0 * 9.0)
    assert in_air == 279 and round(S20) == 9
    for x0, fill, n, name, said, seed, far in ((0.55, SKY, 279, "one litre of air", "279 mg of oxygen", 3, 0.24), (7.2, WET, 9, "one litre of water", "9 mg of oxygen", 8, 1.3)):
        room(c, x0, 0.95, x0 + 5.6, 6.5, fill, INK, 1.3)
        dots(c, spread(n, x0 + 0.17, 1.12, x0 + 5.43, 6.33, seed, far), 2.3)
        words(c, x0 + 2.8, 6.9, rf"\textbf{{{name}}}")
        words(c, x0 + 2.8, 0.5, said, STUFF)


@figure("e2-08-three-views-oxygen-in-water", size=(FULL, 2.8), kind="three-views",
        alt="Three panels. What you see: water with fish that hang under the surface. What the molecules do: about thirty molecules of water, crowded, and between them one molecule of oxygen, two atoms side by side. What we write: O2 dissolved, 9.09 milligrams in a litre, and one O2 for about 200,000 H2O.")
def views(c):
    page(c, FULL, 2.8)
    for x0, said in ((0.1, "What you see"), (4.6, "What the molecules do"), (9.1, "What we write")):
        words(c, x0 + 2.13, 6.75, rf"\textbf{{{said}}}")
        card(c, x0, 0.3, x0 + 4.25, 6.35)
    room(c, 0.16, 0.36, 4.29, 6.29, SKY, None)
    room(c, 0.16, 0.36, 4.29, 4.7, WET, None)
    waves(c, 0.16, 4.29, 4.7)
    for x, s, flip in ((1.0, 0.42, False), (2.4, 0.5, True), (3.6, 0.38, False)):
        swimmer(c, x, 4.62 - 0.9 * s, s, 55 if flip else -55, "#475569", right=flip)
    room(c, 4.66, 0.36, 8.79, 6.29, WET, None)
    rng = np.random.default_rng(4)
    middle = np.array((6.75, 3.3))
    places = [p for p in spread(46, 4.95, 0.66, 8.5, 6.0, 9, 0.66) if np.linalg.norm(p - middle) > 0.85]
    for p in places:
        ch.molecule(c, tuple(p), "H2O", r=0.19, turn=float(rng.uniform(0, 360)), show="none")
    c.circle(tuple(middle), 0.62, color=STUFF, fill="white", width=1.2)
    ch.molecule(c, tuple(middle), "O2", r=0.19, turn=25, show="none")
    per = 998.2 / 18.015 / (S20 / 1000 / 31.998)
    assert 190_000 < per < 200_000
    words(c, 11.2, 5.45, r"$\mathrm{O_2}$ in water")
    words(c, 11.2, 4.55, r"9.09 mg/L", STUFF)
    words(c, 11.2, 3.95, r"at 20 °C, full", GREY, size=FINE)
    c.segment((9.5, 3.45), (12.95, 3.45), color=GREY, width=0.6)
    words(c, 11.2, 2.85, r"one $\mathrm{O_2}$ for")
    words(c, 11.2, 2.3, r"about 200,000 $\mathrm{H_2O}$")
    words(c, 11.2, 1.2, r"$\mathrm{O_2}$ is not the O of $\mathrm{H_2O}$", STUFF, size=FINE)


@figure("e2-08-oxygen-against-warmth", size=(FULL, 3.0), kind="graph",
        alt="Oxygen in clean water, from 0 to 16 milligrams in a litre, against the temperature from 0 to 30 degrees Celsius. Two falling lines, flatter to the right. The upper one, at the sea, goes from 14.6 at 0 degrees through 9.1 at 20 to 7.6 at 30. The lower one, about 700 metres higher, lies 8 percent below it.")
def warmth(c):
    page(c, FULL, 3.0)
    data = rows("A1/oxygen-in-water/extract/oxygen.csv")
    data = [r for r in data if float(r["temperature_C"]) <= 30]
    t = [float(r["temperature_C"]) for r in data]
    sea, hill = ([float(r[f"oxygen_mg_per_L_at_{k}_mmHg"]) for r in data] for k in (760, 700))
    p = Plot(c, (1.5, 1.25, 12.9, 6.9), (0, 30), (0, 16))
    p.axes(range(0, 31, 5), range(0, 17, 4), "temperature, °C", "oxygen, mg/L")
    for y in (4, 8, 12, 16):
        p.level(y, color=tint(GREY, 0.75), width=0.4, dash="solid")
    p.points(t, sea, WATER, 1.8)
    p.points(t, hill, SOIL, 1.8)
    keep = [k for k, v in enumerate(t) if v % 5 == 0 and v <= 30]
    p.dots([t[k] for k in keep], [sea[k] for k in keep], 1.9, WATER)
    p.dots([t[k] for k in keep], [hill[k] for k in keep], 1.9, SOIL)
    p.text(6.5, 13.9, "at the sea, 1013 hPa", WATER, pos="right")
    p.text(5.2, 9.3, "700 m higher, 933 hPa", SOIL, pos="center")
    p.show("9.1", (22, 10.9), 20.1, 9.35, WATER, pos=90)
    p.show("half of the first value", (25.2, 4.6), 29.8, 7.3, WATER, pos=-90)


def sunrise(day):
    """The sun rises and sets, in hours of the clock of Greenwich, at 52.0 degrees north and 0.8 degrees east on a day of the year."""
    tilt = math.radians(23.44) * math.sin(2 * math.pi * (284 + day) / 365)
    north = math.radians(52.0)
    half = math.degrees(math.acos((math.sin(math.radians(-0.833)) - math.sin(north) * math.sin(tilt)) / (math.cos(north) * math.cos(tilt)))) / 15
    b = 2 * math.pi * (day - 81) / 364
    noon = 12 - 0.8 / 15 - (9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b)) / 60
    return noon - half, noon + half


@figure("e2-08-day-and-night", size=(FULL, 3.2), kind="graph",
        alt="Oxygen in a river over three days, from 6 to 11 milligrams in a litre. A wave with three hills: it is lowest near sunrise, at about 7 to 8, and highest late in the afternoon, at 9 to 11. The nights are grey, and in each of them the line falls. A broken line, the saturation, stays near 9.6. Only the last hills reach above it.")
def day(c):
    page(c, FULL, 3.2)
    data = [r for r in rows("E2/stour-oxygen-2018/extract/three-weeks.csv") if "2018-09-01" <= r["time"][:10] <= "2018-09-03"]
    assert len(data) == 144
    start = datetime(2018, 9, 1)
    h = [(datetime.fromisoformat(r["time"]) - start).total_seconds() / 3600 for r in data]
    o = [float(r["oxygen_mg_per_L"]) for r in data]
    s = [100 * float(r["oxygen_mg_per_L"]) / float(r["oxygen_percent_of_saturation"]) for r in data]
    p = Plot(c, (1.3, 1.45, 13.1, 7.1), (0, 72), (6, 12))
    dark = [0.0]
    for k in range(3):
        a, b = sunrise(244 + k)
        assert 5.0 < a < 5.4 and 18.5 < b < 18.9
        dark += [24 * k + a, 24 * k + b]
    dark.append(72.0)
    for a, b in zip(dark[::2], dark[1::2], strict=True):
        p.room(a, b, NIGHT, 0.72)
    p.axes(range(0, 73, 6), range(6, 13), "", "oxygen, mg/L", fx=lambda v: str(int(v) % 24))
    p.points(h, s, GREY, 1.2, "dashed")
    p.points(h, o, STUFF, 1.8)
    for k in range(3):
        p.text(24 * k + 12, 6.0, "", INK)
        words(c, p.at(24 * k + 12, 0)[0], 0.62, f"{k + 1} September", size=FINE)
    words(c, 7.2, 0.18, "hour of the day", size=FINE)
    p.text(12, 10.35, "saturation", GREY, size=FINE)
    p.text(12, 11.5, "light", INK, size=FINE)
    p.text(24, 11.5, "dark", INK, size=FINE)


@figure("e2-08-check-dawn", size=(FULL, 2.75), kind="graph",
        alt="The oxygen of a pond over two days on squared paper, in milligrams in a litre. It is lowest at about six o'clock on both days and highest at about five in the afternoon. The hill of the second day is much lower. A stands on the first rise, B at the first top, C at the second lowest point, D on the second rise at noon.")
def dawn(c):
    page(c, FULL, 2.75)
    step = 0.05
    t = np.arange(-48, 48 + step / 2, step)
    o = np.empty_like(t)
    o[0] = 6.0
    for k in range(1, len(t)):
        u = t[k - 1]
        light = math.sin(math.pi * ((u % 24) - 5.5) / 13.5) ** 0.35 if 5.5 < u % 24 < 19 else 0.0
        o[k] = o[k - 1] + step * ((0.62 if u >= 24 else 1.0) * 1.3 * light - 0.65 + 0.05 * (8.5 - o[k - 1]))
    at = lambda h: float(np.interp(h, t, o))
    for d in (0, 24):
        low = t[(t >= d + 2) & (t < d + 10)][np.argmin(o[(t >= d + 2) & (t < d + 10)])] - d
        assert 5.4 < low < 6.6, low
    keep = t >= 0
    p = Plot(c, (1.3, 1.3, 13.1, 6.3), (0, 48), (0, 14))
    for x in range(0, 49, 3):
        p.upright(x, color=tint(GREY, 0.75), width=0.4, dash="solid")
    for y in range(0, 15, 2):
        p.level(y, color=tint(GREY, 0.75), width=0.4, dash="solid")
    p.axes(range(0, 49, 6), range(0, 15, 2), "", "oxygen, mg/L", fx=lambda v: str(int(v) % 24))
    p.points(t[keep], o[keep], GREY, 1.8)
    for name, h, pos in (("A", 9.5, 180), ("B", 17, 90), ("C", 30, -90), ("D", 36, 110)):
        c.point(p.at(h, at(h)), color=INK, r=2.2, hollow=True)
        p.text(h, at(h), rf"\textbf{{{name}}}", pos=pos, gap=4)
    for k in (0, 1):
        words(c, p.at(24 * k + 12, 0)[0], 0.4, f"day {k + 1}, hour", size=FINE)


@figure("e2-08-problem-night", size=(FULL, 2.7), kind="graph",
        alt="The oxygen of a river in one night on squared paper. Six rings at the hours 0, 2, 4, 6, 8 and 10 after sunset fall from 9.0 through 7.4, 6.3, 5.4 and 4.8 to 4.3 milligrams in a litre, first fast and then slowly. A broken line at 9.0 is the saturation.")
def night(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.5, 1.25, 12.9, 6.2), (0, 10), (0, 10))
    for x in range(0, 11):
        p.upright(x, color=tint(GREY, 0.75), width=0.4, dash="solid")
    for y in range(0, 11):
        p.level(y, color=tint(GREY, 0.75), width=0.4, dash="solid")
    p.axes(range(0, 11, 2), range(0, 11, 2), "hours after sunset", "oxygen, mg/L")
    values = (9.00, 7.44, 6.29, 5.44, 4.81, 4.34)
    for k, v in enumerate(values):
        assert abs(9 - 6 * (1 - math.exp(-0.3 * k)) - v) < 0.006
    dotted(p, 9.0, "saturation", 9.9, pos="left")
    p.dots(range(0, 11, 2), values, 2.6, STUFF, hollow=True)
    for k, v in enumerate(values):
        p.text(2 * k + (0.14 if k == 0 else 0), v - (0.75 if k == 0 else 0.0), f"{v:.2f}", pos="right" if k == 0 else 45, gap=0 if k == 0 else 3, size=FINE, halo=True)


def beaker(c, x, y, w, h, level, warm=False):
    """A clear cup that stands on (x, y), a little wider above."""
    out = lambda t: w / 2 * (0.84 + 0.16 * t)
    top = y + level * h
    c.polygon([(x - out(0), y), (x + out(0), y), (x + out(level), top), (x - out(level), top)], fill=tint(BLUE, 0.6), color=None)
    c.segment((x - out(level), top), (x + out(level), top), color=WATER, width=1.1)
    c.path([(x - out(1), y + h), (x - out(0), y), (x + out(0), y), (x + out(1), y + h)], color=INK, width=1.3)
    return out


@figure("e2-08-lab-bubbles", size=(FULL, 2.8), kind="apparatus",
        alt="Two clear cups with water. Cup A at the left stands on the table, taken out of the refrigerator for a moment, with four small bubbles on its wall. Cup B at the right stands in a bowl of warm water with a thermometer, and many small bubbles sit on its wall and on its ground.")
def lab(c):
    page(c, FULL, 2.8)
    ground(c, 0.3, 13.16, 1.1, GREY)
    out = beaker(c, 3.0, 1.1, 2.3, 3.5, 0.72)
    for side, h in ((-1, 0.2), (1, 0.33), (1, 0.55), (-1, 0.5)):
        c.circle((3.0 + side * (out(h) - 0.09), 1.1 + 3.5 * h), 0.055, color=WATER, fill="white", width=0.8)
    words(c, 3.0, 5.0, r"\textbf{A}")
    words(c, 3.0, 0.5, "cold, from the refrigerator", WATER)
    bowl = [(6.5 + 0.0, 3.6), (6.75, 2.2), (7.3, 1.35), (7.9, 1.1), (11.0, 1.1), (11.6, 1.35), (12.15, 2.2), (12.4, 3.6)]
    wet = [(6.6, 3.05), (6.75, 2.2), (7.3, 1.35), (7.9, 1.1), (11.0, 1.1), (11.6, 1.35), (12.15, 2.2), (12.3, 3.05)]
    c.polygon(wet, fill="#F9D9C3", color=None, layer=FILL)
    c.segment(wet[0], wet[-1], color="#B45309", width=1.0)
    c.path(bowl, color=INK, width=1.6)
    out = beaker(c, 9.2, 1.2, 2.3, 3.5, 0.72)
    for k in range(9):
        for side in (-1, 1):
            h = 0.06 + 0.072 * k + (0.02 if side > 0 else 0)
            c.circle((9.2 + side * (out(h) - 0.1), 1.2 + 3.5 * h), 0.07, color=WATER, fill="white", width=0.8)
    for k in range(6):
        c.circle((8.5 + 0.28 * k, 1.31), 0.07, color=WATER, fill="white", width=0.8)
    for x, h in ((9.0, 0.45), (9.5, 0.3), (9.3, 0.62)):
        c.circle((x, 1.2 + 3.5 * h), 0.08, color=WATER, fill="white", width=0.8)
        c.arrow((x, 1.35 + 3.5 * h), (x, 1.75 + 3.5 * h), color=GREY, width=0.7)
    words(c, 9.2, 5.1, r"\textbf{B}")
    words(c, 9.4, 0.5, "in warm water, 30 °C at most", "#B45309")
    c.polygon([(11.42, 2.1), (11.58, 2.1), (11.98, 5.6), (11.82, 5.6)], fill="white", color=INK, width=0.9)
    c.segment((11.52, 2.2), (11.7, 3.8), color="#2563EB", width=1.6)
    c.path([(11.95, 5.2), (12.15, 5.5), (12.2, 5.8)], color=GREY, width=0.7)
    words(c, 12.1, 6.1, "thermometer", size=FINE)
    c.segment((7.0, 4.95), (8.17, 3.25), color=GREY, width=0.7)
    words(c, 6.7, 5.25, "bubbles on the wall", size=FINE)


@figure("e2-08-summary-oxygen", size=(FULL, 3.3), kind="drawing",
        alt="In the middle a tub of water, 9 milligrams of oxygen when it is full. From above two arrows pay in: the air, and green things in the light. Below two arrows take out: all that breathes, and microbes that eat waste. At the right three cards: food for microbes, salts for algae, warmth.")
def summary(c):
    page(c, FULL, 3.3)
    c.polygon([(2.3, 2.95), (6.7, 2.95), (6.7, 4.55), (2.3, 4.55)], fill=tint(BLUE, 0.5), color=None, layer=FILL)
    c.segment((2.3, 4.55), (6.7, 4.55), color=WATER, width=1.2)
    c.path([(2.3, 5.3), (2.3, 2.95), (6.7, 2.95), (6.7, 5.3)], color=INK, width=2.0)
    dots(c, spread(9, 2.6, 3.95, 6.4, 4.4, 2, 0.35), 2.2)
    words(c, 4.5, 3.5, "9 mg/L when full")
    cloud(c, 2.0, 7.45, 0.55)
    words(c, 2.75, 7.6, "the air", AIR, pos="right")
    sun(c, 5.1, 7.45, 0.25)
    words(c, 5.65, 7.6, "green things, in the light", LIFE, pos="right")
    c.arrow((3.2, 7.1), (3.2, 5.0), color=STUFF, width=2.6)
    c.arrow((5.8, 7.1), (5.8, 5.0), color=STUFF, width=2.6)
    words(c, 4.5, 6.1, "pays in", STUFF)
    c.arrow((3.2, 2.75), (3.2, 1.2), color=STUFF, width=2.6)
    c.arrow((5.8, 2.75), (5.8, 1.2), color=STUFF, width=2.6)
    words(c, 4.5, 2.0, "takes out", STUFF)
    words(c, 2.6, 0.7, "all that breathes")
    words(c, 6.35, 0.7, "microbes that eat waste")
    words(c, 11.0, 6.95, r"\textbf{How people empty it}")
    for y, one, two, ink in ((5.6, "food for microbes", "a pipe: the sag", SOIL), (3.75, "salts for algae", "N and P: the dead zone", GREEN), (1.9, "warmth", "less room, more breathing", "#B45309")):
        c.rounded_rect(8.75, y - 0.72, 13.25, y + 0.72, 0.14, color=ink, width=1.3, fill=tint(ink, 0.9))
        words(c, 11.0, y + 0.27, rf"\textbf{{{one}}}", ink)
        words(c, 11.0, y - 0.28, two, size=FINE)
