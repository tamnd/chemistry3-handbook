"""E2, Chapter 13: a street in a year, and cheap boxes beside stations. Every dot is measured or computed from measured pairs."""

import collections

from _e2_13 import (
    BACK,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LAMP,
    LINE,
    MEASURED,
    STUFF,
    Plot,
    figure,
    grain,
    math,
    mix,
    np,
    page,
    rect,
    rows,
    rule,
    spread,
    way,
    words,
)

COLOURS = "real"
BOX = "#B8720B"
DARKBLUE = "#0369A1"
PM = "PM$_{2.5}$"
PAIRS = rows("E2/cheap-sensor/extract/days.csv")
STATION = np.array([float(r["station_ug_m3"]) for r in PAIRS])
SENSOR = np.array([float(r["sensor_ug_m3"]) for r in PAIRS])
HUMID = np.array([float(r["humidity_percent"] or "nan") for r in PAIRS])
CORRECTED = 0.524 * SENSOR - 0.0862 * HUMID + 5.75


@figure("e2-13-red-beam", size=(FULL, 3.0), kind="drawing",
        alt="Left, a station: air with grains is drawn through a round filter, and the filter with its grey spot lies on a balance that reads 0.24 milligrams more than before. Right, a box: a fan draws grains through a red beam from a lamp, and an eye at the side sees the light that the grains throw to it.")
def beam(c):
    page(c, FULL, 3.0)
    words(c, 3.1, 7.2, r"\textbf{the station weighs}")
    words(c, 10.0, 7.2, r"\textbf{the box counts light}")
    c.segment((6.45, 0.4), (6.45, 7.3), color=mix("#6B7280", 0.5), width=0.8)
    # the station: a pipe with a filter
    c.path([(0.7, 6.4), (1.35, 5.7), (1.35, 2.3)], color=INK, width=1.3)
    c.path([(3.0, 6.4), (2.35, 5.7), (2.35, 2.3)], color=INK, width=1.3)
    rect(c, 1.2, 3.75, 2.5, 3.93, "#A8A29E", INK, 0.9, layer=FILL)
    for j, (u, v) in enumerate(spread(16, 1.5, 4.15, 2.2, 6.3, seed=1, far=0.3)):
        grain(c, u, v, 0.06, "#57534E", j)
    for j in range(7):
        grain(c, 1.45 + 0.13 * j, 4.0, 0.06, "#57534E", j + 20)
    way(c, (1.85, 3.5), (1.85, 2.0), colour=BLUE, width=2.0)
    words(c, 1.85, 1.5, "clean air", DARKBLUE, size=FINE)
    words(c, 2.7, 3.85, "filter", pos="right", size=FINE)
    c.rounded_rect(3.75, 1.4, 6.0, 2.35, 0.08, fill="#E5E7EB", color=INK, width=1.1, layer=FILL)
    rect(c, 4.15, 1.6, 5.6, 2.1, "#0F172A", INK, 0.7, layer=FILL)
    words(c, 4.87, 1.85, r"\textbf{+0.24 mg}", "#86EFAC", size=FINE)
    rect(c, 4.0, 2.55, 5.75, 2.65, "#D1D5DB", INK, 0.9, layer=FILL)
    c.segment((4.87, 2.35), (4.87, 2.55), color=INK, width=1.6)
    c.polygon([(4.87 + 0.65 * math.cos(a), 2.83 + 0.14 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40)], fill="#D6D3D1", color=INK, width=0.8, layer=FILL)
    c.polygon([(4.87 + 0.42 * math.cos(a), 2.84 + 0.08 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40)], fill="#78716C", color=None, layer=FILL)
    way(c, (3.4, 4.6), (4.6, 3.25), colour=GREY, width=1.6)
    words(c, 4.2, 4.55, "after a day", GREY, pos="right", size=FINE)
    words(c, 4.87, 0.9, "balance", size=FINE)
    # the box
    c.rounded_rect(7.3, 1.35, 12.9, 6.3, 0.18, fill="#FAFAF9", color=INK, width=1.4, layer=BACK)
    y = 3.55
    c.polygon([(8.5, y - 0.12), (12.5, y - 0.12), (12.5, y + 0.12), (8.5, y + 0.12)], fill=mix(LAMP, 0.55), color=None, layer=BACK)
    rect(c, 7.6, y - 0.3, 8.5, y + 0.3, mix(LAMP, 0.25), INK, 1.0, layer=FILL)
    words(c, 8.05, y - 0.65, "lamp", size=FINE)
    rect(c, 12.35, y - 0.32, 12.6, y + 0.32, INK, INK, 0.8, layer=FILL)
    for j, (u, v) in enumerate(spread(17, 9.7, 1.8, 11.1, 3.3, seed=3, far=0.33)):
        grain(c, u, v, 0.06, "#57534E", j)
    for j, u in enumerate((9.85, 10.35, 10.85)):
        grain(c, u, y + (-0.04, 0.05, -0.02)[j], 0.08, "#57534E", j + 9)
        c.segment((u, y + 0.15), (10.35 + 0.35 * (u - 10.35), 5.0), color=LAMP, width=0.9, dash="dashed")
    eye = [(10.35 + 0.55 * u, 5.35 + 0.26 * (1 - u * u)) for u in np.linspace(-1, 1, 30)]
    c.polygon(eye + [(a, 10.7 - b) for a, b in reversed(eye)], fill="white", color=INK, width=1.2, layer=FILL)
    c.circle((10.35, 5.35), 0.17, fill=INK, color=INK)
    words(c, 11.1, 5.35, "eye", pos="right", size=FINE)
    way(c, (10.4, 0.55), (10.4, 1.65), colour="#57534E", width=1.8)
    words(c, 10.15, 0.85, "the fan draws air in", pos="left", size=FINE)


@figure("e2-13-sensor-against-station", size=(FULL, 3.6), kind="graph",
        alt="About 1500 dots, each a day of one box: the number of the box against that of the station, in micrograms per cubic metre. A line marks equal values. The cloud rises with the line and lies above it: where the station has 20, most boxes read from 25 to 45. One more dot, at 60 and 123, lies outside the picture.")
def against(c):
    page(c, FULL, 3.6)
    p = Plot(c, (1.4, 1.15, 12.9, 8.3), (0, 50), (0, 90))
    p.axes(range(0, 51, 10), range(0, 91, 10), rf"station, {PM} in µg/m$^3$", rf"box, {PM} in µg/m$^3$")
    out = 0
    for a, b in zip(STATION[::8], SENSOR[::8], strict=True):
        if a > 50 or b > 90:
            out += 1
            continue
        c.point(p.at(a, b), color=mix(BOX, 0.25), r=0.9)
    assert out == 1, out
    p.points((0, 50), (0, 50), COMPUTED, 1.6)
    p.text(43, 38.5, "box = station", COMPUTED, pos="right")


BANDS = ((0, 30), (30, 50), (50, 70), (70, 101))


@figure("e2-13-humid-days", size=(FULL, 2.9), kind="graph",
        alt="Four columns for the ratio of box to station: 0.91 on days with less than 30 percent humidity, 1.45 from 30 to 50 percent, 1.76 from 50 to 70, and 2.11 from 70 percent on. A thin line marks 1. Open marks for the corrected box lie at 0.98 to 1.01 in all four.")
def humid(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.4, 1.3, 10.2, 6.6), (0, 4), (0, 2.4))
    p.axes((), (0, 0.5, 1.0, 1.5, 2.0), "", "box divided by station", fy="{:.1f}")
    for k, (a, b) in enumerate(BANDS):
        at = (HUMID >= a) & (HUMID < b)
        raw, good = SENSOR[at].mean() / STATION[at].mean(), CORRECTED[at].mean() / STATION[at].mean()
        rect(c, *p.at(k + 0.2, 0), *p.at(k + 0.8, raw), mix(BOX, 0.4), BOX, 1.0, layer=FILL)
        p.text(k + 0.5, 0.25, f"{raw:.2f}", INK)
        p.dots((k + 0.5,), (good,), 4.4, COMPUTED, hollow=True)
        words(c, p.at(k + 0.5, 0)[0], 0.95, ("under 30", "30 to 50", "50 to 70", "70 or more")[k], size=FINE)
    p.level(1, color=INK, width=0.9, dash="solid")
    words(c, 5.8, 0.4, "humidity in the box, percent")
    words(c, 10.35, p.at(0, 1)[1], "here it is right", pos="right")
    words(c, 10.35, p.at(0, 1.65)[1], "as it is sold", BOX, pos="right")
    words(c, 10.35, p.at(0, 0.62)[1], "with the correction", COMPUTED, pos="right")
    c.point(p.at(4.18, 0.38), color=COMPUTED, r=4.4, hollow=True)


@figure("e2-13-many-wrong", size=(FULL, 3.4), kind="graph",
        alt="The typical error of a mean against the number of boxes from 1 to 100, both scales by factors. Boxes as sold: 8.8 for one, 6 for four, 5.2 for sixteen, and it stops at 4.8. Corrected boxes: 2.5 for one, 1.3 for four, 0.6 for sixteen, 0.25 for a hundred, a straight fall.")
def many(c):
    page(c, FULL, 3.4)
    keep = ~np.isnan(HUMID)
    raw, good = (SENSOR - STATION)[keep], (CORRECTED - STATION)[keep]
    p = Plot(c, (1.5, 1.2, 10.4, 7.6), (0, 2), (math.log10(0.2), 1.06))
    for y in (0.2, 0.5, 1, 2, 5, 10):
        v = p.at(0, math.log10(y))[1]
        rule(c, 1.5, 10.4, v, mix("#6B7280", 0.8), 0.5)
        c.segment((1.41, v), (1.5, v), color=INK, width=0.6)
        words(c, 1.32, v, f"{y:g}", pos="left", size=FINE)
    for n in (1, 2, 4, 8, 16, 32, 100):
        u = p.at(math.log10(n), 0)[0]
        c.segment((u, 1.11), (u, 1.2), color=INK, width=0.6)
        words(c, u, 0.85, str(n), size=FINE)
    p.axes((), (), "", r"error of the mean, µg/m$^3$")
    words(c, 5.95, 0.35, "number of boxes $n$")
    rng = np.random.default_rng(13)
    x = np.linspace(0, 2, 200)
    for err, color, name, y in ((raw, BOX, "as they are sold", 6.0), (good, COMPUTED, "with the correction", 0.27)):
        b, s = err.mean(), err.std()
        p.points(x, 0.5 * np.log10(b * b + s * s / 10**x), color, 1.4)
        for n in (1, 2, 4, 8, 16, 32, 100):
            m = rng.choice(err, (4000, n)).mean(axis=1)
            p.dots((math.log10(n),), (0.5 * math.log10(np.mean(m * m)),), 3.4, color, hollow=True)
        words(c, 10.6, p.at(0, math.log10(y))[1], name, color, pos="right", size=FINE)
    p.level(math.log10(abs(raw.mean())), color=LINE, width=1.1)
    words(c, 10.6, p.at(0, math.log10(4.3))[1], "the shift", LINE, pos="right", size=FINE)


# ------------------------------------------------------------------------------------------------ one year of one street
def year():
    """The day of the year and the mean of each day of Riverside in 2024 that has 18 hours or more."""
    days = collections.defaultdict(list)
    for r in rows("E2/street-hours/extract/riverside.csv"):
        if r["PM25_ug_m3"] != "nan":
            days[r["hour"][:10]].append(float(r["PM25_ug_m3"]))
    first = np.datetime64("2024-01-01")
    return [(int((np.datetime64(d) - first).astype(int)), float(np.mean(v))) for d, v in sorted(days.items()) if len(v) >= 18]


@figure("e2-13-six-starts", size=(FULL, 3.3), kind="graph",
        alt="Seven rows. The whole year has a mean of 12.6 and eight days above 35. Six series with a filter on every sixth day have means from 12.0 to 13.5, all close to the line of the whole year. Of the eight bad days they caught 2, 1, 2, 2, 0 and 1.")
def six(c):
    page(c, FULL, 3.3)
    got = year()
    bad = [d for d, v in got if v > 35]
    whole = float(np.mean([v for _, v in got]))
    assert (len(got), len(bad), round(whole, 1)) == (359, 8, 12.6)
    p = Plot(c, (3.3, 1.2, 8.5, 6.9), (0, 15), (0, 7))
    p.axes((0, 5, 10, 15), (), r"mean, µg/m$^3$", "")
    p.upright(whole, 0, 7, COMPUTED, 1.0)
    words(c, 11.0, 7.75, "days above 35 µg/m$^3$")
    words(c, 11.0, 7.3, "that it caught", GREY, size=FINE)
    for k in range(7):
        mine = got if k == 0 else [(d, v) for d, v in got if d % 6 == k - 1]
        y = p.at(0, 6.5 - k)[1]
        m = float(np.mean([v for _, v in mine]))
        words(c, 3.1, y, r"\textbf{the whole year}" if k == 0 else f"from {k} January", pos="left", size=FINE)
        color = "#475569" if k == 0 else BLUE
        rect(c, 3.3, y - 0.24, p.at(m, 0)[0], y + 0.24, mix(color, 0.5), color, 0.9, layer=FILL)
        words(c, 5.0, y, f"{m:.1f}", size=FINE)
        days = {d for d, _ in mine}
        for j, d in enumerate(bad):
            c.circle((9.35 + 0.42 * j, y), 0.14, fill=STUFF if d in days else "white", color=STUFF if d in days else mix("#6B7280", 0.4), width=0.9)
        words(c, 12.85, y, str(sum(d in days for d in bad)), STUFF, size=FINE)
    rule(c, 0.4, 13.1, p.at(0, 6)[1], GREY, 0.6)


# ------------------------------------------------------------------------------------------------ two problems
@figure("e2-13-problem-sensor", size=(FULL, 3.4), kind="graph",
        alt="25 dots for 25 boxes on 8 July 2019, box against the mean of its station, with the line of equal values and a dashed line at 35 for both. No station has a mean above 35. Nine boxes are. Eight of them are the filled dots of Iowa, from 17 to 32 for the station and from 38 to 64 for the box.")
def one_day(c):
    page(c, FULL, 3.4)
    place = collections.defaultdict(list)
    for r in PAIRS:
        if r["day"] == "2019-07-08":
            place[r["place"]].append((float(r["station_ug_m3"]), float(r["sensor_ug_m3"])))
    assert len(place) == 25
    p = Plot(c, (1.4, 1.15, 11.0, 7.75), (0, 40), (0, 70))
    p.axes(range(0, 41, 10), range(0, 71, 10), r"station, µg/m$^3$", r"box, µg/m$^3$")
    p.points((0, 40), (0, 40), COMPUTED, 1.4)
    p.text(23, 19.5, "box = station", COMPUTED, pos="right", size=FINE)
    p.level(35, color=LINE, width=1.0)
    p.upright(35, color=LINE, width=1.0)
    words(c, 11.15, p.at(0, 35)[1], "35", LINE, pos="right", size=FINE)
    for name, v in place.items():
        a, b = np.mean(v, axis=0)
        p.dots((a,), (b,), 3.2, STUFF if name.startswith("IA") else MEASURED, hollow=not name.startswith("IA"))
    c.point((11.5, 6.9), color=STUFF, r=3.2)
    words(c, 11.7, 6.9, "Iowa", pos="right", size=FINE)
    c.point((11.5, 6.4), color=MEASURED, r=3.2, hollow=True)
    words(c, 11.7, 6.4, "elsewhere", pos="right", size=FINE)


@figure("e2-13-problem-one-week", size=(FULL, 3.6), kind="graph",
        alt="Eight days from 3 to 10 March 2019 at one place. Station: 6.4, 6.2, 8.5, 9.2, 7.4, 8.0, 14.6, 14.1. Box: 6.7, 4.9, 5.8, 15.9, 11.8, 12.4, 30.9, 22.0. Below, the humidity in the box: 36, 26, 36, 61, 70, 69, 61 and 50 percent.")
def one_week(c):
    page(c, FULL, 3.6)
    mine = sorted((r for r in PAIRS if r["place"] == "WA1" and "2019-03-03" <= r["day"] <= "2019-03-10"), key=lambda r: r["day"])
    days = [int(r["day"][-2:]) for r in mine]
    assert days == list(range(3, 11)), days
    p = Plot(c, (1.4, 3.9, 11.0, 8.2), (2.5, 10.5), (0, 35))
    p.axes((), (0, 10, 20, 30), "", r"µg/m$^3$")
    for key, color, name in (("station_ug_m3", MEASURED, "station"), ("sensor_ug_m3", BOX, "box")):
        v = [float(r[key]) for r in mine]
        p.points(days, v, color, 0.9)
        p.dots(days, v, 3.2, color, hollow=key != "station_ug_m3")
        words(c, 11.15, p.at(0, v[-1])[1], name, color, pos="right")
    q = Plot(c, (1.4, 1.15, 11.0, 3.2), (2.5, 10.5), (0, 100))
    q.axes(range(3, 11), (0, 50, 100), "day of March 2019", "")
    for d, r in zip(days, mine, strict=True):
        rect(c, *q.at(d - 0.3, 0), *q.at(d + 0.3, float(r["humidity_percent"])), mix(BLUE, 0.4), BLUE, 0.9, layer=FILL)
    words(c, 11.15, 2.4, "humidity,", DARKBLUE, pos="right")
    words(c, 11.15, 1.95, "percent", DARKBLUE, pos="right")
