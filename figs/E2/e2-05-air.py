"""E2, Chapter 5: five days of London, two balloons, a lid of eight days, six cities, and three problems with a graph."""

from _e2_05 import (
    BACK,
    COMPUTED,
    DUST,
    FINE,
    FULL,
    GREY,
    INK,
    NO,
    NO2,
    O3,
    STUFF,
    Plot,
    datetime,
    day_means,
    figure,
    math,
    mix,
    np,
    page,
    ring,
    rows,
    tint,
    words,
)

COLOURS = "real"
COLD = "#1D4ED8"
MG = 64.06 / 22.414                       # mg/m3 of sulfur dioxide in one ppm, at 0 degrees C and 1 atm


def column(path, key):
    return np.array([float(r[key]) for r in rows(path)])


def grid(p, ticks, color=GREY, k=0.8):
    for y in ticks:
        p.level(y, color=tint(color, k), width=0.4, dash="solid")


@figure("e2-05-london-1952", size=(FULL, 3.6), kind="graph",
        alt="Two graphs under each other for 1 to 15 December 1952. Above, deaths a day: about 300 on the first four days, 410 on the 5th, 590, 900, 915 on the 8th, 795 on the 9th, and still 430 on the 15th. Below, sulfur dioxide rises from 0.14 to 0.70 ppm and smoke from 0.35 to 1.65 mg in a cubic metre during the fog, and both fall within one day.")
def london(c):
    page(c, FULL, 3.6)
    top = Plot(c, (1.5, 4.35, 12.3, 8.1), (0, 15), (0, 1000))
    low = Plot(c, (1.5, 1.05, 12.3, 3.45), (0, 15), (0, 0.8))
    for p in (top, low):
        p.room(4, 9, GREY, 0.86)
    a, b = top.at(0, 270), top.at(15, 322)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GREY, 0.7), color=None, layer=BACK)
    top.level(296, color=GREY, width=0.8, dash="solid")
    top.axes((), (0, 200, 400, 600, 800, 1000), "", "deaths in a day")
    path = "E2/london-1952/extract/"
    day, dead = column(path + "days.csv", "day_of_december"), column(path + "days.csv", "deaths")
    for d, n in zip(day, dead, strict=True):
        top.upright(d - 0.5, 0, n, color=mix("#1F2328", 0.55), width=1.4, dash="solid")
    top.dots(day - 0.5, dead, 2.8, INK)
    top.text(4.9, 900, "fog", GREY)
    top.text(7.7, 925, "915 on the 8th", pos="right", size=FINE)
    top.upright(12.0, 322, 640, color=GREY, width=0.7, dash="solid")
    top.text(14.9, 700, "mean of the first four days: 296", GREY, pos="left", size=FINE)
    t, gas, soot = (column(path + "air.csv", k) for k in ("days_after_1_december_0h", "SO2_ppm", "smoke_mg_m3"))
    low.axes((), (0, 0.2, 0.4, 0.6, 0.8), "", r"SO$_2$, ppm")
    low.points(t, gas, STUFF, 1.7)
    low.dots(t, gas, 2.2, STUFF)
    low.points(t, soot * 0.4, DUST, 1.5, "dashed")
    low.dots(t, soot * 0.4, 1.8, DUST)
    for v in (0, 0.5, 1.0, 1.5, 2.0):
        x, y = low.at(15, 0.4 * v)
        c.segment((x, y), (x + 0.09, y), color=INK, width=0.6)
        words(c, x + 0.16, y, f"{v:g}", DUST, pos="right", size=FINE, tick=True)
    c.segment(low.at(15, 0), low.at(15, 0.8), color=INK, width=0.8)
    words(c, 13.1, 3.75, "smoke, mg/m$^3$", DUST, pos="left")
    low.text(7.75, 0.68, "SO$_2$", STUFF, pos="right")
    low.text(4.7, 0.62, "smoke", DUST, pos="left")
    for d in range(1, 16):
        words(c, low.at(d - 0.5, 0)[0], 0.75, f"{d}", size=FINE, tick=True)
    words(c, 6.9, 0.3, "day of December 1952")


def sounding(name, top):
    """Heights over the ground in km and temperatures of one balloon, up to the height top in km."""
    r = rows(f"E2/lid-soundings/extract/{name}.csv")
    z = (np.array([float(x["height_m"]) for x in r]) - float(r[0]["height_m"])) / 1000
    t = np.array([float(x["temperature_C"]) for x in r])
    return z[z <= top], t[z <= top]


@figure("e2-05-temperature-kink", size=(FULL, 3.4), kind="graph",
        alt="Two graphs of height over the ground, to 1.8 km, against temperature. 6 December: the line begins at minus 5.3 degrees, jumps to plus 2 within 300 m and stays between 0 and 4 degrees. A parcel that starts 3 degrees warmer meets the line below 100 m. 10 December: the line falls from minus 0.2 to minus 15 degrees, and the parcel stays to the right of it.")
def kink(c):
    page(c, FULL, 3.4)
    for x0, name, said, meet in ((1.2, "with-a-lid", "6 December 2024", 0), (7.6, "without-a-lid", "10 December 2024", 1)):
        z, t = sounding(name, 1.83)
        p = Plot(c, (x0, 1.15, x0 + 5.5, 7.1), (-17, 6), (0, 1.8))
        grid(p, (0.5, 1.0, 1.5))
        p.axes((-15, -10, -5, 0, 5), (0, 0.5, 1.0, 1.5), "temperature, $^\\circ$C", "height over the ground, km")
        words(c, x0 + 2.75, 8.0, rf"\textbf{{{said}}}")
        if not meet:
            a, b = p.at(-17, 0.053), p.at(6, 0.345)
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill="#FDE8D8", color=None, layer=BACK)
            p.text(-16.5, 0.2, "the lid", STUFF, pos="right")
        s = np.array((0, 1.8 if meet else 0.6))
        p.points(t[0] + 3 - 9.8 * s, s, DUST, 1.4, "dashed")
        p.points(np.append(t[:-1][z[:-1] <= 1.8], np.interp(1.8, z, t)), np.append(z[:-1][z[:-1] <= 1.8], 1.8), COLD, 2.0)
        p.dots(t[z <= 1.8], z[z <= 1.8], 1.7, COLD)
        if meet:
            p.text(-9.6, 0.62, "air", COLD)
            p.text(-0.6, 0.62, "smoke", DUST, pos="right")
        else:
            p.text(1.2, 1.32, "air", COLD, pos="left")
            p.text(-9.0, 0.7, "smoke", DUST)


@figure("e2-05-a-lid-of-eight-days", size=(FULL, 2.9), kind="graph",
        alt="Fine dust in Salt Lake City, one dot a day. About 8 micrograms in a cubic metre until 30 November, 18.9 on 1 December, then up to 34.1 on the 5th, 31.9 on the 7th, 21.2 on the 8th, and 3.7 on the 9th. A straight line goes through the days from the first to the fifth with a slope of 3.8 a day.")
def eight(c):
    page(c, FULL, 2.9)
    means = day_means("salt-lake-city", "PM25_ug_m3")
    start = datetime.date(2024, 11, 28)
    x = np.arange(15)
    y = np.array([means[start + datetime.timedelta(int(k))] for k in x])
    p = Plot(c, (1.4, 1.05, 13.0, 6.5), (-0.6, 14.6), (0, 40))
    grid(p, (10, 20, 30, 40))
    p.room(2.5, 10.5, DUST, 0.88)
    p.axes((), (0, 10, 20, 30, 40), "", r"PM$_{2.5}$, µg/m$^3$")
    p.points((2.6, 7.6), (y[3] - 0.4 * 3.8, y[3] + 4.6 * 3.8), COMPUTED, 1.4, "dashed")
    p.points(x, y, DUST, 0.7)
    p.dots(x, y, 3.0, DUST)
    p.text(6.5, 37.5, "eight days under a lid", DUST)
    p.text(4.3, 20, r"3.8 µg/m$^3$ more each day", COMPUTED, pos="right")
    p.text(12.6, 16.5, "the lid is gone")
    c.segment(p.at(12.0, 14.6), p.at(11.1, 5.2), color=GREY, width=0.7)
    for k in x:
        d = start + datetime.timedelta(int(k))
        words(c, p.at(k, 0)[0], 0.75, f"{d.day}", size=FINE, tick=True)
    words(c, p.at(1, 0)[0], 0.3, "November")
    words(c, p.at(8.5, 0)[0], 0.3, "December 2024")


@figure("e2-05-check-lid", size=(FULL, 2.8), kind="graph",
        alt="Three small graphs of height against temperature. A: 1 degree colder up to 150 m, then warmer up to 500 m, then colder. B: colder with height all the way to 1200 m. C: colder up to 900 m, then warmer, then colder again.")
def three_mornings(c):
    page(c, FULL, 2.8)
    curves = {"A": ((-2, 0), (-3.3, 150), (3, 400), (-4.2, 1200)), "B": ((3, 0), (-9, 1200)), "C": ((3, 0), (-6, 900), (-2, 1050), (-3, 1200))}
    for k, (name, points) in enumerate(curves.items()):
        x0 = 1.35 + 4.25 * k
        p = Plot(c, (x0, 1.1, x0 + 3.2, 6.0), (-10, 5), (0, 1200))
        grid(p, range(150, 1201, 150))
        p.axes((-10, -5, 0, 5), (0, 300, 600, 900, 1200), "$^\\circ$C", "m")
        words(c, x0 + 1.6, 6.6, rf"\textbf{{{name}}}")
        p.points([a for a, _ in points], [b for _, b in points], COLD, 2.0)


CITIES = rows("E2/six-cities/extract/cities.csv")


def city_value(r, key):
    return float(r[key])


@figure("e2-05-six-cities", size=(FULL, 3.3), kind="graph",
        alt="The ratio of the death rate to that of Portage against fine dust, for 1974 to 1989. Portage 11.4 and 1.00, Topeka 12.4 and 1.06, Watertown 15.4 and 1.06, St. Louis 19.2 and 1.15, Harriman 20.9 and 1.19, Steubenville 29.0 and 1.31. Upright bars show the ranges; only that of Steubenville stays above 1.00.")
def cities(c):
    page(c, FULL, 3.3)
    p = Plot(c, (1.5, 1.15, 13.0, 7.4), (8, 32), (0.8, 1.6))
    grid(p, (0.9, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6))
    p.axes((10, 15, 20, 25, 30), (0.8, 1.0, 1.2, 1.4, 1.6), r"mean of PM$_{2.5}$, µg/m$^3$", "death rate, Portage = 1.00", fy="{:.1f}")
    p.level(1.0, color=INK, width=1.0)
    for r in CITIES[:6]:
        x, y = city_value(r, "PM25_ug_m3"), city_value(r, "rate_ratio")
        if r["city"] != "Portage":
            low, high = city_value(r, "low"), city_value(r, "high")
            p.upright(x, low, high, color=mix(STUFF, 0.35), width=1.3, dash="solid")
            for v in (low, high):
                p.points((x - 0.18, x + 0.18), (v, v), mix(STUFF, 0.35), 1.3)
        p.dots([x], [y], 3.6, STUFF)
        dx, dy, pos = {"Portage": (-0.1, -0.045, "left"), "Topeka": (-0.3, 0.03, "left"), "St. Louis": (-0.3, 0.01, "left"), "Watertown": (0.3, -0.16, "right"), "Steubenville": (-0.3, 0.01, "left")}.get(r["city"], (0.3, 0.01, "right"))
        p.text(x + dx, y + dy, r["city"], pos=pos, size=FINE, halo=True)


@figure("e2-05-air-got-better", size=(FULL, 3.2), kind="graph",
        alt="Arrows from the values of 1974 to 1989 to those of 1990 to 1998. Steubenville goes from 29.0 and 1.31 to 22.0 and 1.06, St. Louis from 19.2 and 1.15 to 13.4 and 0.96, Harriman from 20.9 and 1.19 to 18.1 and 1.10, Watertown from 15.4 and 1.06 to 12.1 and 0.82. Topeka goes a little to the right, from 12.4 to 13.1, and down from 1.06 to 1.01.")
def better(c):
    page(c, FULL, 3.2)
    p = Plot(c, (1.5, 1.15, 13.0, 7.2), (8, 32), (0.75, 1.4))
    grid(p, (0.8, 0.9, 1.1, 1.2, 1.3, 1.4))
    p.axes((10, 15, 20, 25, 30), (0.8, 1.0, 1.2, 1.4), r"mean of PM$_{2.5}$, µg/m$^3$", "death rate, Portage = 1.00 in each period", fy="{:.1f}")
    p.level(1.0, color=INK, width=1.0)
    spots = {"Topeka": (12.15, 1.085, "left"), "Watertown": (14.6, 0.9, "right"), "Harriman": (21.3, 1.2, "right"), "St. Louis": (15.6, 1.115, "left"), "Steubenville": (26.8, 1.19, "right"),
             "Portage": (10.6, 0.965, "left")}
    for r, s in zip(CITIES[:6], CITIES[6:], strict=True):
        a, b = p.at(city_value(r, "PM25_ug_m3"), city_value(r, "rate_ratio")), p.at(city_value(s, "PM25_ug_m3"), city_value(s, "rate_ratio"))
        name = r["city"]
        ink = COLD if name == "Topeka" else STUFF
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
        c.segment(a, (b[0] - 0.24 * u[0], b[1] - 0.24 * u[1]), color=ink, width=1.7)
        base = (b[0] - 0.26 * u[0], b[1] - 0.26 * u[1])
        c.polygon([b, (base[0] - 0.12 * u[1], base[1] + 0.12 * u[0]), (base[0] + 0.12 * u[1], base[1] - 0.12 * u[0])], fill=ink, color=ink, width=0.6)
        c.point(a, color=ink, r=3.0)
        x, y, pos = spots[name]
        p.text(x, y, name, ink, pos=pos, size=FINE, halo=True)


@figure("e2-05-problem-busy-road", size=(FULL, 2.9), kind="graph",
        alt="Three curves against the distance from a road, 0 to 400 m. NO falls from 40 ppb to under 5, nitrogen dioxide from 34 to about 10, and ozone rises from 16 to 40.")
def road(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.4, 1.15, 12.0, 6.5), (0, 400), (0, 50))
    grid(p, (10, 20, 30, 40, 50))
    p.axes(range(0, 401, 50), (0, 10, 20, 30, 40, 50), "distance from the road, m", "ppb")
    d = np.linspace(0, 400, 161)
    x = np.array([ring(50, 12 + 62.5 * math.exp(-v / 124)) for v in d])
    fresh = 12 + 62.5 * np.exp(-d / 124)
    for y, color in ((x, O3), (50 - x, NO2), (fresh - 50 + x, NO)):
        p.points(d, y, color, 2.2)
    for v, said, color in ((x[-1], "ozone", O3), (50 - x[-1], "NO$_2$", NO2), (fresh[-1] - 50 + x[-1], "NO", NO)):
        p.text(406, v, said, color, pos="right")


@figure("e2-05-problem-five-days", size=(FULL, 2.9), kind="graph",
        alt="Sulfur dioxide in milligrams in a cubic metre from 1 to 11 December 1952. The dots stay near 0.4 until the 4th, rise to 1.1 on the 5th, 1.5, 1.9 and 2.0 at the beginning of the 8th, and fall to 0.3 at the beginning of the 10th. A straight dashed line starts at 0.4 at the beginning of the 4th and passes 2.0 before the end of the 5th.")
def five(c):
    page(c, FULL, 2.9)
    path = "E2/london-1952/extract/air.csv"
    t, gas = column(path, "days_after_1_december_0h"), column(path, "SO2_ppm") * MG
    p = Plot(c, (1.4, 1.1, 13.0, 6.5), (0, 10), (0, 3))
    grid(p, (0.5, 1, 1.5, 2, 2.5, 3))
    p.axes((), (0, 1, 2, 3), "", "sulfur dioxide, mg/m$^3$")
    for k in range(11):
        x = p.at(k, 0)[0]
        c.segment((x, 1.01), (x, 1.1), color=INK, width=0.6)
        if k < 10:
            words(c, p.at(k + 0.5, 0)[0], 0.8, f"{k + 1}", size=FINE, tick=True)
    words(c, 7.2, 0.32, "day of December 1952")
    ok = t <= 10
    p.points(t[ok], gas[ok], STUFF, 0.7)
    p.dots(t[ok], gas[ok], 3.2, STUFF)
    p.points((3, 3 + 2.6 / 0.95), (0.4, 3.0), COMPUTED, 1.8, "dashed")
    p.text(4.9, 2.62, "a box without wind", COMPUTED, pos="left")
    p.text(7.3, 2.05, "measured", STUFF, pos="right")


@figure("e2-05-check-loop", size=(FULL, 2.6), kind="graph",
        alt="Columns for two moments. Moment 1: NO 3 ppb, nitrogen dioxide 9, ozone 50. Moment 2: NO 0, nitrogen dioxide 22, ozone 35.")
def loop_check(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.4, 1.1, 12.8, 5.7), (0, 8), (0, 60))
    grid(p, (10, 20, 30, 40, 50, 60))
    p.axes((), (0, 20, 40, 60), "", "ppb")
    for k, values in enumerate(((3, 9, 50), (0, 22, 35))):
        for i, (v, color, said) in enumerate(zip(values, (NO, NO2, O3), ("NO", "NO$_2$", "ozone"), strict=True)):
            x = 0.55 + 4 * k + i
            if v:
                c.polygon([p.at(x, 0), p.at(x + 0.8, 0), p.at(x + 0.8, v), p.at(x, v)], fill=tint(color, 0.6), color=color, width=1.1)
            p.text(x + 0.4, v + 3.6, f"{v}", color, size=FINE)
            words(c, p.at(x + 0.4, 0)[0], 0.8, said, color)
        words(c, p.at(1.95 + 4 * k, 0)[0], 0.28, rf"\textbf{{Moment {k + 1}}}")
