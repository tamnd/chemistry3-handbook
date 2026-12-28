"""E2, Chapter 4: what is measured in the sky. The hole year by year, a year over the pole, the gases of the treaty, two photographs."""

import datetime
import itertools

from _e2_04 import (
    AIR,
    BACK,
    BLUE,
    COMPUTED,
    FINE,
    FULL,
    GREY,
    INK,
    STUFF,
    Plot,
    figure,
    math,
    mix,
    np,
    page,
    rows,
    tint,
    words,
)
from chb.figlib import MARK, photo

COLOURS = "real"
COLD = "#1D4ED8"
MONTHS = ["J", "F", "M", "A", "M{}", "J{}", "J{}{}", "A{}", "S", "O", "N", "D"]      # the empty braces tell equal letters apart for the translations


def column(path, key):
    return np.array([float(r[key]) for r in rows(path)])


def holes():
    path = "E2/ozone-watch/extract/hole-by-year.csv"
    return column(path, "year"), column(path, "area_million_km2"), column(path, "minimum_DU")


def mean(years, values, a, b):
    return values[(years >= a) & (years <= b)].mean()


@figure("e2-04-one-good-year", size=(FULL, 3.1), kind="graph",
        alt="The area of the ozone hole in each spring from 1979 to 2025. It rises from nearly zero to about 25 million square kilometres in the late 1990s. Three years are far below their neighbours: 1988 with 10, 2002 with 12 and 2019 with 9. The mean of 2000 to 2009 is 22.7 and that of 2010 to 2019 is 20.0.")
def good(c):
    page(c, FULL, 3.1)
    year, area, _ = holes()
    p = Plot(c, (1.4, 0.75, 13.1, 6.95), (1978, 2026), (0, 30))
    for y in (10, 20, 30):
        p.level(y, color=tint(GREY, 0.78), width=0.4, dash="solid")
    p.axes(range(1980, 2026, 5), range(0, 31, 10), "", "area of the hole in spring, million km$^2$")
    warm = (1988, 2002, 2019)
    for y, a in zip(year, area, strict=True):
        p.upright(y, 0, a, color=mix(STUFF if y in warm else AIR, 0.45), width=1.0, dash="solid")
    p.dots(year, area, 2.4, AIR)
    for y in warm:
        a = area[year == y][0]
        p.dots([y], [a], 3.4, STUFF)
        p.text(y, a - 1.7, f"{y}", STUFF, size=FINE, halo=True)
    for a, b in ((2000, 2009), (2010, 2019)):
        m = mean(year, area, a, b)
        p.level(m, a - 0.4, b + 0.4, color=COMPUTED, width=2.2, dash="solid")
        p.text((a + b) / 2, 28.4, f"mean {m:.1f}", COMPUTED)
        p.upright((a + b) / 2, m, 27.5, color=COMPUTED, width=0.6, dash="solid")


@figure("e2-04-hole-area-and-minimum", size=(FULL, 3.6), kind="graph",
        alt="Two graphs under each other with the years from 1979 to 2025. Above the area of the hole, with a grey band up to 9.9 million square kilometres. Below the lowest ozone, with a grey band from 178 DU upwards. In the area the years from 1984 leave the band, except 2019. In the lowest ozone all years from 1983 leave it.")
def two(c):
    page(c, FULL, 3.6)
    year, area, low = holes()
    top = Plot(c, (1.4, 4.85, 13.1, 8.35), (1978, 2026), (0, 30))
    bottom = Plot(c, (1.4, 0.75, 13.1, 3.95), (1978, 2026), (80, 240))
    for p, values, edge, ticks, title, digits, spots in (
        (top, area, (0, 9.9), (0, 10, 20, 30), "area, million km$^2$", 1, ((2005.4, 16, 2000, 2009), (2013.6, 14.5, 2010, 2019))),
        (bottom, low, (178, 240), (100, 150, 200), "lowest ozone, DU", 0, ((2006.2, 141, 2000, 2009), (2013.6, 161, 2010, 2019)))):
        a, b = p.at(1978, edge[0]), p.at(2026, edge[1])
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GREY, 0.82), color=None, layer=BACK)
        p.axes(range(1980, 2026, 5) if p is bottom else (), ticks, "", title)
        p.dots(year, values, 2.4, STUFF)
        for s, e in ((2000, 2009), (2010, 2019)):
            m = mean(year, values, s, e)
            p.level(m, s - 0.4, e + 0.4, color=COMPUTED, width=2.2, dash="solid")
        for x, y, s, e in spots:
            p.text(x, y, f"mean {mean(year, values, s, e):.{digits}f}", COMPUTED, size=FINE)
    bottom.text(2022, 228, "the start, with its scatter", GREY, pos="left", size=FINE)
    top.text(1998, 4.5, "the start, with its scatter", GREY, pos="left", size=FINE)


def hours_of_sun(day, latitude=-75.0):
    """Hours of the day with the middle of the sun over the horizon, bent by the air by 0.57 degrees."""
    g = 2 * math.pi * (day - 1) / 365
    tilt = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    f = math.radians(latitude)
    x = (math.sin(math.radians(-0.57)) - math.sin(f) * math.sin(tilt)) / (math.cos(f) * math.cos(tilt))
    return 24 / math.pi * math.acos(max(-1.0, min(1.0, x)))


@figure("e2-04-year-over-the-pole", size=(FULL, 3.6), kind="graph",
        alt="Three graphs under each other with the months of 2024. The coldest air falls below 195 K in May and rises above it in November. The hours of sun at 75 degrees south go to zero from May to early August. The lowest ozone is near 250 DU, falls from August to 107 DU on 5 October, and comes back above 220 DU in December.")
def year_over(c):
    page(c, FULL, 3.6)
    data = rows("E2/ozone-watch/extract/south-2024.csv")
    day = np.arange(1, len(data) + 1)
    first = [(datetime.date(2024, m, 1) - datetime.date(2024, 1, 1)).days + 1 for m in range(1, 13)] + [367]
    cold = np.array([float(r["coldest_50hPa_K"]) for r in data])
    ozone = np.array([float(r["ozone_minimum_DU"]) if r["ozone_minimum_DU"] else np.nan for r in data])
    frames = ((5.95, 8.45, (175, 225), (180, 200, 220)), (3.95, 4.95, (0, 24), (0, 12, 24)), (0.7, 2.95, (80, 280), (100, 150, 200, 250)))
    titles = ("coldest air at 50 hPa, K", "hours of sun at 75$^\\circ$ south", "lowest ozone, DU")
    plots = []
    for (y0, y1, ys, ticks), title in zip(frames, titles, strict=True):
        p = Plot(c, (1.4, y0, 13.1, y1), (1, 367), ys)
        p.axes((), ticks, "", title)
        for d in first[1:-1]:
            p.upright(d, color=tint(GREY, 0.72), width=0.5, dash="solid")
        plots.append(p)
    top, mid, low = plots
    under = day[cold < 195]
    for p in plots:
        p.room(under[0], under[-1], COLD, 0.92)
    top.level(195, color=COLD, width=1.1)
    top.points(day, cold, COLD, 1.6)
    top.text(8, 190.5, "195 K", COLD, pos="right", size=FINE)
    top.text((under[0] + under[-1]) / 2, 214, "cold enough for clouds", COLD, size=FINE)
    mid.points(day, [hours_of_sun(d) for d in day], "#B45309", 1.6)
    low.level(220, color=STUFF, width=1.1)
    ok = ~np.isnan(ozone)
    low.points(day[ok], ozone[ok], STUFF, 1.6)
    low.text(8, 204, "220 DU", STUFF, pos="right", size=FINE)
    k = int(np.nanargmin(ozone))
    low.dots([day[k]], [ozone[k]], 2.6, STUFF)
    low.text(day[k] - 14, ozone[k] - 4, "107 DU on 5 October", STUFF, pos="left", size=FINE)
    for m in range(12):
        words(c, low.at((first[m] + first[m + 1]) / 2, 80)[0], 0.4, MONTHS[m], size=FINE, tick=True)


@figure("e2-04-check-north", size=(FULL, 2.9), kind="graph",
        alt="Two curves of the coldest air at 50 hPa through one winter. The south falls below 195 K in the middle of May and stays there until the middle of October. The north, moved by half a year, is below 195 K only from the middle of December to the middle of February, and only by about 3 degrees.")
def north(c):
    page(c, FULL, 2.9)
    s = np.array([float(r["coldest_mean_1979_2025_K"]) for r in rows("E2/ozone-watch/extract/south-2024.csv")])
    n = column("E2/ozone-watch/extract/north-2024-2025.csv", "coldest_mean_K")
    p = Plot(c, (1.4, 1.3, 13.1, 6.55), (0, 366), (178, 226))
    for y in range(180, 221, 10):
        p.level(y, color=tint(GREY, 0.78), width=0.4, dash="solid")
    first = np.array([0, 31, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335, 366])
    p.axes((), range(180, 221, 10), "", "coldest air at 50 hPa, K")
    for m in range(12):
        p.upright(first[m], color=tint(GREY, 0.8), width=0.4, dash="solid")
        x = p.at((first[m] + first[m + 1]) / 2, 178)[0]
        words(c, x, 1.0, MONTHS[m], COLD, size=FINE)
        words(c, x, 0.6, MONTHS[(m + 6) % 12], COMPUTED, size=FINE)
    words(c, 1.3, 1.0, "south", COLD, pos="left", size=FINE)
    words(c, 1.3, 0.6, "north", COMPUTED, pos="left", size=FINE)
    p.level(195, color=INK, width=1.0)
    p.text(5, 193, "195 K", pos="right", size=FINE)
    p.points(np.arange(len(s)) + 0.5, s, COLD, 1.9)
    p.points(np.arange(len(n)) + 0.5, n, COMPUTED, 1.9)
    p.text(188, 186.3, "south", COLD)
    p.text(188, 198.5, "north", COMPUTED)


@figure("e2-04-two-gases-after-the-stop", size=(FULL, 3.1), kind="graph",
        alt="Two gases in the air from 1979 to 2019. CFC-12 rises from 289 to 544 parts per trillion in 2002 and falls slowly to 505 in 2019. A dashed line shows it with the tap shut, at 461 in 2019. Trichloroethane rises from 77 to 130 in 1992 and falls to 1.6 in 2019.")
def gases(c):
    page(c, FULL, 3.1)
    path = "E2/stopped-gases/extract/yearly.csv"
    year, slow, fast = (column(path, k) for k in ("year", "CFC_12_ppt", "CH3CCl3_ppt"))
    p = Plot(c, (1.5, 0.75, 13.0, 6.95), (1978, 2024), (0, 600))
    for y in range(100, 601, 100):
        p.level(y, color=tint(GREY, 0.78), width=0.4, dash="solid")
    p.axes(range(1980, 2021, 5), range(0, 601, 100), "", "parts per trillion, ppt")
    t = np.linspace(2002, 2019, 40)
    p.points(t, 544.3 * np.exp(-(t - 2002) / 102), COMPUTED, 1.5, "dashed")
    p.dots(year, slow, 2.4, STUFF)
    p.dots(year, fast, 2.4, COLD)
    p.text(2019.5, 504.6, "505", STUFF, pos="right", size=FINE)
    p.text(2019.5, 544.3 * math.exp(-17 / 102), "461", COMPUTED, pos="right", size=FINE)
    p.text(2019.5, 14, "1.6", COLD, pos="right", size=FINE)
    p.text(1979, 560, "CFC-12, lasts 102 years", STUFF, pos="right")
    p.text(1994, 160, "trichloroethane, lasts 5 years", COLD, pos="right")
    p.text(2016.5, 425, "computed: the tap shut in 2002", COMPUTED, pos="left", size=FINE)


@figure("e2-04-cfc-11-too-slow", size=(FULL, 2.7), kind="graph",
        alt="Emissions of CFC-11 in thousand tonnes in a year. The points are 57 in 2012, 78 in 2017 and 45 in 2019. A dashed line falls slowly from the first point: so it should have gone without new production. The room between the line and the points is shaded.")
def slow_fall(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.5, 0.75, 13.0, 5.95), (2011, 2021), (0, 100))
    for y in range(25, 101, 25):
        p.level(y, color=tint(GREY, 0.78), width=0.4, dash="solid")
    p.axes(range(2011, 2022), range(0, 101, 25), "", "CFC-11 given off, thousand tonnes in a year")
    year, given = (2012, 2017, 2019), (57, 78, 45)
    line = lambda t: 57 - 2.0 * (t - 2012)
    c.polygon([p.at(2012, 57), p.at(2017, 78), p.at(2019, 45), p.at(2019, line(2019))], fill=tint(STUFF, 0.85), color=None, layer=BACK)
    p.points((2012, 2020), (line(2012), line(2020)), GREY, 1.4, "dashed")
    p.points(year, given, STUFF, 0.8)
    p.dots(year, given, 3.6, STUFF)
    for t, g, dx, dy, pos in ((2012, 57, 0, 8, "center"), (2017, 78, 0, 8, "center"), (2019, 45, 0.2, 5, "right")):
        p.text(t + dx, g + dy, f"{g}", STUFF, pos=pos)
    p.text(2015.2, 61.5, "new production", STUFF)
    p.text(2014.2, 38, "so it should have gone, a sketch", GREY)


@figure("e2-04-world-avoided", size=(FULL, 3.0), kind="graph",
        alt="The mean ozone of the earth from 1970 to 2070. A line for the world without a treaty falls from 315 DU in 1974 faster and faster, passes 220 DU shortly before 2040, and ends at 110 DU in 2065. Dots for the measured world stay between 280 and 303 DU from 1979 to 2025.")
def avoided(c):
    page(c, FULL, 3.0)
    path = "E2/ozone-watch/extract/belts-by-year.csv"
    p = Plot(c, (1.5, 0.75, 13.0, 6.7), (1970, 2070), (0, 350))
    for y in range(100, 301, 100):
        p.level(y, color=tint(GREY, 0.78), width=0.4, dash="solid")
    p.axes(range(1970, 2071, 10), range(0, 301, 100), "", "mean ozone of the earth, DU")
    knots = ((1974, 315, -0.5), (2039, 220, -2.4), (2065, 110, -5.0))
    ts, ys = [], []
    for (a, u, m), (b, v, n) in itertools.pairwise(knots):
        s = np.linspace(0, 1, 40)
        ts += list(a + s * (b - a))
        ys += list((2 * s**3 - 3 * s**2 + 1) * u + (s**3 - 2 * s**2 + s) * (b - a) * m + (3 * s**2 - 2 * s**3) * v + (s**3 - s**2) * (b - a) * n)
    p.points(ts, ys, COMPUTED, 1.8)
    for t, y, _ in knots:
        (x, v), d = p.at(t, y), 0.11
        for s in (-1, 1):
            c.segment((x - d, v - d * s), (x + d, v + d * s), color=INK, width=1.3)
    p.dots(column(path, "year"), column(path, "global_DU"), 1.9, STUFF)
    p.text(2036, 205, "220 DU, shortly before 2040", COMPUTED, pos="left", size=FINE)
    p.text(2062, 87, "110 DU in 2065", COMPUTED, pos="left", size=FINE)
    p.text(2027, 297, "our world, measured", STUFF, pos="right")
    p.text(2010, 150, "without a treaty, a model", COMPUTED)


STOPS = ((0, (0, 0, 0)), (50, (93, 0, 140)), (100, (126, 0, 189)), (190, (0, 0, 192)), (270, (0, 187, 192)), (310, (0, 192, 13)), (385, (186, 192, 0)), (440, (192, 157, 0)),
         (500, (192, 6, 0)), (600, (192, 0, 127)), (700, (255, 255, 255)))


@figure("e2-04-hole-map-1979-2006", size=(FULL, 3.3), kind="map",
        alt="Two maps of the southern half of the earth side by side, with the pole in the middle. In October 1979 the ozone over Antarctica is green and light blue, about 300 DU. In October 2006 a large violet and dark blue patch with less than 200 DU covers the whole continent. A legend shows the colours from 0 to 700 DU.")
def maps(c):
    p = photo.show(c, photo.read("photos/ozone-over-antarctica-1979-2006"), width=13.2, credit=False)
    for x, said in ((358, "October 1979"), (1110, "October 2006")):
        u, v = p.p((x, 0))
        words(c, u, v + 0.3, said)
    x0, x1, y = 2.2, 11.0, p.p((0, 716))[1] - 0.45
    n = 140
    for k in range(n):
        d = 700 * (k + 0.5) / n
        (a, s), (b, t) = next(q for q in itertools.pairwise(STOPS) if q[0][0] <= d <= q[1][0])
        f = (d - a) / (b - a)
        colour = "#" + "".join(f"{round(i + f * (j - i)):02X}" for i, j in zip(s, t, strict=True))
        u = x0 + (x1 - x0) * k / n
        c.polygon([(u, y), (u + (x1 - x0) / n + 0.01, y), (u + (x1 - x0) / n + 0.01, y + 0.22), (u, y + 0.22)], fill=colour, color=None, layer=BACK)
    c.polygon([(x0, y), (x1, y), (x1, y + 0.22), (x0, y + 0.22)], color=INK, width=0.6)
    for d in range(0, 701, 100):
        u = x0 + (x1 - x0) * d / 700
        c.segment((u, y - 0.08), (u, y), color=INK, width=0.6)
        words(c, u, y - 0.28, f"{d}", size=FINE, tick=True)
    words(c, x1 + 0.45, y + 0.11, "DU", pos="right", size=FINE)


@figure("e2-04-ice-cloud", size=(FULL, 2.9), kind="photograph",
        alt="A photograph of a wide sky after sunset with a bright cloud in bands of pink, yellow and pale green. Under it a dark hill with a round white cover of an antenna on its top.")
def cloud_photo(c):
    p = photo.show(c, photo.read("photos/ice-cloud-mcmurdo"), width=13.2, credit=False)
    x, y = p.p((948, 505))
    q = (x - 1.2, y + 0.75)
    c.segment((x, y), q, color="white", width=2.4, layer=MARK)
    c.segment((x, y), q, width=0.8, layer=MARK)
    c.label(q, "the cover of an antenna, on a hill", pos="left", math=False, halo=True)


A, B = (30, 120, 110, 35, 5), (20, 80, 150, 70, 10)                             # DU in slices of 10 km from the ground up, invented


@figure("e2-04-check-du", size=(FULL, 2.8), kind="drawing",
        alt="Two columns of air, A and B, cut into five slices of 10 km, with the ozone of each slice in DU. A from the ground up: 30, 120, 110, 35, 5. B from the ground up: 20, 80, 150, 70, 10.")
def slices(c):
    page(c, FULL, 2.8)
    y0, h = 0.6, 1.14
    for k in range(6):
        y = y0 + k * h
        c.segment((1.45, y), (12.4, y), color=tint(GREY, 0.7), width=0.5, layer=BACK)
        words(c, 1.3, y, f"{10 * k}", pos="left", size=FINE, tick=True)
    words(c, 0.7, y0 + 5 * h + 0.42, "height, km", pos="right")
    for x, name, values in ((3.0, "A", A), (8.2, "B", B)):
        for k, v in enumerate(values):
            y = y0 + k * h
            c.polygon([(x, y), (x + 3.2, y), (x + 3.2, y + h), (x, y + h)], fill=mix(BLUE, 0.95 - 0.75 * v / 150), color=INK, width=0.8)
            words(c, x + 1.6, y + h / 2, rf"\textbf{{{v}}}", halo=True)
        words(c, x + 1.6, y0 + 5 * h + 0.42, rf"\textbf{{{name}}}")
    words(c, 11.75, y0 + 2.5 * h, "DU", GREY)
