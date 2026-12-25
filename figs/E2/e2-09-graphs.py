"""E2, Chapter 9: the graphs. The speed of sinking, two towns and their typhoid, the strong form against the pH, time and dose, two
dangers, and the tap water of Rennes in 2025."""

from _e2_09 import (
    BACK,
    COMPUTED,
    FINE,
    FULL,
    GREEN,
    GREY,
    INK,
    STUFF,
    WATER,
    WET,
    Ladder,
    Plot,
    box,
    figure,
    glass,
    lines,
    math,
    np,
    page,
    rows,
    speed,
    strong,
    ten,
    tint,
    words,
)

def stem(c, x0, x, y, color):
    """A dot at x with a thin line from the axis. A bar would lie on a scale in powers of ten, which has no zero."""
    c.segment((x0, y), (x, y), color=tint(color, 0.45), width=1.6)
    c.point((x, y), color=color, r=3.0)


NEED = 3 / (3.6 * 3600)                   # m/s, down by 3 m in 3.6 hours


def powers(frame, plot, ks, x=True):
    """The ticks of a scale in powers of ten."""
    c = plot.c
    for k in ks:
        if x:
            a = plot.at(k, 0)[0]
            c.segment((a, frame[1] - 0.09), (a, frame[1]), color=INK, width=0.6)
            words(c, a, frame[1] - 0.34, ten(k), size=FINE)
        else:
            b = plot.at(0, k)[1]
            c.segment((frame[0] - 0.09, b), (frame[0], b), color=INK, width=0.6)
            words(c, frame[0] - 0.16, b, ten(k), pos="left", size=FINE)


@figure("e2-09-speed-against-size", size=(FULL, 3.1), kind="graph",
        alt="Speed of sinking against diameter, both in powers of ten. Two straight lines of the same slope. The line of rock is about 160 times above the line of a loose floc. A dashed level line marks 0.23 millimetres in a second. A dot for clay of 1 micrometre lies far below it, a dot for a floc of 500 micrometres above it.")
def size(c):
    page(c, FULL, 3.1)
    frame = (1.6, 1.25, 10.3, 7.0)
    p = Plot(c, frame, (-1, 3), (-6, 1))                                             # log10 of micrometres, and of mm/s
    p.axes((), (), "", "speed in mm/s")
    powers(frame, p, range(-1, 4))
    powers(frame, p, range(-6, 2), x=False)
    words(c, 5.95, 0.4, "diameter in µm")
    v = lambda k, heavier: np.log10(1000 * speed(10.0 ** np.asarray(k) * 1e-6, heavier))
    p.curve(lambda k: v(k, 1650), -1, 2, COMPUTED, 1.8)
    p.curve(lambda k: v(k, 10), 1, 3, COMPUTED, 1.8, dash="dashed")
    p.level(math.log10(1000 * NEED), color=STUFF)
    p.dots([0], [v(0, 1650)], 2.6, COMPUTED)
    p.dots([math.log10(500)], [v(math.log10(500), 10)], 2.6, COMPUTED)
    p.text(0.12, float(v(0, 1650)) - 0.95, "clay, 1 µm: 8 cm in a day", pos="right", size=FINE)
    p.text(1.55, 0.25, "rock", COMPUTED, pos="left")
    p.text(1.75, -2.45, "loose floc", COMPUTED, pos="right")
    a, b = p.at(3, math.log10(1000 * NEED))
    lines(c, a + 0.15, b + 0.22, ("3 m in", "3.6 hours"), 0.44, color=STUFF, size=FINE)
    a, b = p.at(math.log10(500), v(math.log10(500), 10))
    c.segment((a, b), (10.45, b + 0.75), color=GREY, width=0.6)
    lines(c, 10.5, b + 1.0, ("floc, 0.5 mm:", "3 m in 37 minutes"), 0.44, size=FINE)


@figure("e2-09-check-sink", size=(FULL, 2.9), kind="graph",
        alt="Days for 3 metres against the diameter in micrometres, both in powers of ten. A falling line with three dots. A lies at 1 micrometre and 39 days, B at 2.3 micrometres and 7 days, C at 16 micrometres and 0.15 days.")
def sink(c):
    page(c, FULL, 2.9)
    frame = (3.0, 1.25, 11.2, 6.5)
    p = Plot(c, frame, (-0.3, 1.6), (-1.7, 2.3))
    p.axes((), (), "", "time for 3 m")
    for d in (1, 2, 5, 10, 20):
        a = p.at(math.log10(d), 0)[0]
        c.segment((a, 1.16), (a, 1.25), color=INK, width=0.6)
        words(c, a, 0.91, str(d), size=FINE)
    for hours, name in ((1, "1 hour"), (10, "10 hours"), (24, "1 day"), (168, "1 week"), (720, "30 days")):
        b = p.at(0, math.log10(hours / 24))[1]
        c.segment((2.91, b), (3.0, b), color=INK, width=0.6)
        c.segment((3.0, b), (11.2, b), color=tint(GREY, 0.75), width=0.5, layer=BACK)
        words(c, 2.84, b, name, pos="left", size=FINE)
    words(c, 7.1, 0.3, "diameter in µm")
    days = lambda k: np.log10(3 / speed(10.0 ** np.asarray(k) * 1e-6) / 86400)
    p.curve(days, -0.2, 1.55, COMPUTED, 1.8)
    for name, d in (("A", 1), ("B", 2.3), ("C", 16)):
        k = math.log10(d)
        p.dots([k], [days(k)], 3.0, COMPUTED)
        a, b = p.at(k, days(k))
        words(c, a + 0.3, b + 0.25, r"\textbf{" + name + "}")


CITIES = rows("E2/typhoid-cities/extract/deaths.csv")


def town(name):
    r = [(int(q["year"]), float(q["deaths_per_100000"])) for q in CITIES if q["city"] == name]
    return zip(*r, strict=True)


def deaths(c, names, marks=()):
    frame = (1.35, 1.2, 12.9, 6.55)
    p = Plot(c, frame, (1888, 1932), (0, names[0][3]))
    p.axes(range(1890, 1931, 10), range(0, names[0][3] + 1, names[0][4]), "year", "deaths from typhoid for 100,000 people")
    for name, color, hollow, *_ in names:
        x, y = town(name)
        p.points(x, y, tint(color, 0.45), 0.8)
        p.dots(x, y, 1.9, color, hollow)
    return p


@figure("e2-09-typhoid-falls", size=(FULL, 2.95), kind="graph",
        alt="Deaths from typhoid for 100,000 people in each year from 1889 to 1931. Cincinnati jumps between about 20 and 80 until 1907 and falls to about 7 after 1908, where a dashed line stands. New York lies near 20 until 1907 and falls slowly to about 1.")
def falls(c):
    page(c, FULL, 2.95)
    p = deaths(c, (("Cincinnati", STUFF, False, 80, 20), ("New York", WATER, True)))
    p.upright(1908, 0, 72, GREY)
    p.text(1908.4, 74.5, "1908, Cincinnati: the first step", GREY, pos="right", size=FINE)
    p.text(1909.5, 48, "Cincinnati, which drank a river", STUFF, pos="right")
    p.text(1909.5, 30, "New York, with lakes in the hills", WATER, pos="right")


@figure("e2-09-problem-two-lines", size=(FULL, 2.95), kind="graph",
        alt="Deaths from typhoid for 100,000 people in each year from 1889 to 1931 in Chicago, filled dots, and Cleveland, open dots. Chicago has a peak of about 130 in 1891, and Cleveland one of about 90 in 1903. Both lines are low after about 1915.")
def two(c):
    page(c, FULL, 2.95)
    p = deaths(c, (("Chicago", STUFF, False, 150, 30), ("Cleveland", WATER, True)))
    p.text(1892, 128, "Chicago", STUFF, pos="right")
    p.text(1904, 88, "Cleveland", WATER, pos="right")


@figure("e2-09-hocl-against-ph", size=(FULL, 2.9), kind="graph",
        alt="Share in percent against the pH from 5 to 10. The line of HOCl falls from 100 to 0, the line of the ion rises, and they cross at 50 percent and pH 7.55. A pale band goes from pH 7.3 to 8.3. Dots mark 78 percent at pH 7 and 26 percent at pH 8.")
def shares(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.5, 1.2, 11.2, 6.4), (5, 10), (0, 100))
    p.axes(range(5, 11), range(0, 101, 25), "pH", "share of the chlorine in percent")
    p.room(7.3, 8.3, WATER, 0.85)
    p.curve(lambda x: 100 * strong(x), color=COMPUTED, width=1.9)
    p.curve(lambda x: 100 * (1 - strong(x)), color=STUFF, width=1.9, dash="dashed")
    p.dots([7, 8], [100 * strong(7), 100 * strong(8)], 2.6, COMPUTED)
    p.text(6.88, 72, "78", COMPUTED, pos="left", size=FINE)
    p.text(8.12, 30, "26", COMPUTED, pos="right", size=FINE)
    p.text(5.15, 86, "HOCl, the", COMPUTED, pos="right")
    p.text(5.15, 77, "strong form", COMPUTED, pos="right")
    p.text(8.75, 82, r"its ion, $\mathrm{OCl^-}$", STUFF, pos="right")
    p.text(8.4, 9 + 45, "tap water of", WATER, pos="right", size=FINE)
    p.text(8.4, 9 + 36, "Rennes, 2025", WATER, pos="right", size=FINE)


@figure("e2-09-time-and-dose", size=(FULL, 2.95), kind="graph",
        alt="Left, a straight falling line on a scale of powers of ten: of a thousand germs 1000, 100, 10 and 1 are left after 0, 1, 2 and 3 stretches of time. Right, dots for concentration times minutes against Cryptosporidium: ozone 5, chlorine dioxide 78, chlorine 7200 and chloramine 7200.")
def dose(c):
    page(c, FULL, 2.95)
    frame = (1.2, 1.25, 5.2, 6.4)
    p = Plot(c, frame, (0, 3.4), (-0.2, 3.3))
    p.axes(range(4), (), "stretches of time", "germs that are left")
    powers(frame, p, range(4), x=False)
    p.curve(lambda t: 3 - t, 0, 3.15, COMPUTED, 1.8)
    p.dots(range(4), [3, 2, 1, 0], 2.6, COMPUTED)
    ladder = Ladder(c, 8.6, 13.0, 1.25, 0, 4)
    ladder.axis(top=5.9)
    words(c, 9.9, 0.35, "mg/L times minutes")
    words(c, 6.1, 6.7, r"to stop 90 percent of \textit{Cryptosporidium}", pos="right")
    for k, (name, value) in enumerate((("ozone", 5), ("chlorine dioxide", 78), ("chlorine", 7200), ("chloramine", 7200))):
        y = 5.35 - 1.05 * k
        stem(c, 8.6, ladder.x(value), y, GREEN)
        words(c, 8.45, y, name, pos="left", size=FINE)
        words(c, ladder.x(value) - (0.5 if value > 1000 else 0), y + 0.34, f"about {value}" if value > 1000 else str(value), size=FINE)


@figure("e2-09-check-chlorine", size=(FULL, 1.9), kind="drawing",
        alt="Two tanks of water with the same seven green dots of chlorine. The left one has pH 7.0, the right one pH 8.0. Below each stands a question mark for the share of HOCl.")
def check(c):
    page(c, FULL, 1.9)
    for x, name, ph in ((3.4, "works A", "pH 7.0"), (10.0, "works B", "pH 8.0")):
        box(c, x - 2.2, 1.35, x + 2.2, 3.7, fill=WET)
        words(c, x, 4.35, name)
        words(c, x, 2.5, ph)
        for a, b in ((-1.7, 0.7), (-0.9, -0.75), (-1.6, -0.5), (0.2, 0.8), (1.2, 0.6), (1.6, -0.6), (0.5, -0.8)):
            c.point((x + a, 2.5 + b), color=GREEN, r=2.6)
        words(c, x, 0.75, "share of HOCl: ?", STUFF)


@figure("e2-09-two-dangers", size=(FULL, 2.45), kind="graph",
        alt="Two dots on a scale of powers of ten from 0.1 to 100 for 100,000 people in a year. Typhoid without treatment reaches 43 deaths. By-products of chlorine reach 1.6 cases of bladder cancer, with a range from 0.8 to 2.4.")
def dangers(c):
    page(c, FULL, 2.45)
    ladder = Ladder(c, 4.9, 12.9, 1.35, -1, 2)
    ladder.axis(top=5.6)
    words(c, 8.9, 0.45, "for 100,000 people in a year")
    for y, value, text, low, high, color in ((4.55, 43.4, ("deaths from typhoid,", "Cincinnati 1889 to 1907:", "counted"), 0, 0, STUFF), (2.55, 1.62, ("cases of bladder cancer,", "Europe: calculated, if", "the link is a cause"), 0.84, 2.36, COMPUTED)):
        x = ladder.x(value)
        stem(c, 4.9, x, y, color)
        lines(c, 0.25, y + 0.44, text, 0.44, size=FINE)
        if low:
            a, b = ladder.x(low), ladder.x(high)
            c.segment((a, y), (b, y), color=INK, width=1.3)
            for u in (a, b):
                c.segment((u, y - 0.16), (u, y + 0.16), color=INK, width=1.3)
            words(c, b + 0.2, y, "1.6, range 0.8 to 2.4", pos="right", size=FINE)
        else:
            words(c, x, y + 0.38, "43", size=FINE)


NUMBERS = {r["parameter"]: float(r["median"]) for r in rows("E2/tap-rennes-2025/extract/numbers.csv")}
IN_A_GLASS = (("hydrogencarbonate", "hydrogencarbonate", 1), ("calcium", "calcium", 1), ("chloride", "chloride", 1), ("sodium", "sodium", 1), ("nitrate", "nitrate", 1), ("sulfate", "sulfate", 1),
              ("potassium", "potassium", 1), ("magnesium", "magnesium", 1), ("organic carbon", "organic carbon", 1), ("free chlorine", "chlorine", 1), ("four trihalomethanes", "trihalomethanes", 0.001))


@figure("e2-09-what-stays-in", size=(FULL, 3.3), kind="graph",
        alt="Eleven dots on a scale of powers of ten in milligrams in a glass of 0.2 litres: hydrogencarbonate 26, calcium 11, chloride 11, sodium 4.3, nitrate 3.5, sulfate 2.9, potassium 1.1, magnesium 0.84, organic carbon 0.22, chlorine 0.038 and trihalomethanes 0.0035.")
def stays(c):
    page(c, FULL, 3.3)
    ladder = Ladder(c, 5.7, 13.0, 1.2, -3, 2)
    ladder.axis(top=8.1)
    words(c, 9.35, 0.35, "mg in the glass")
    for k, (key, name, unit) in enumerate(IN_A_GLASS):
        y, mg = 7.75 - 0.6 * k, 0.2 * unit * NUMBERS[key]
        color = WATER if k < 8 else STUFF
        stem(c, 5.7, ladder.x(mg), y, color)
        words(c, 5.55, y, name, pos="left", size=FINE)
        words(c, ladder.x(mg) + 0.18, y, f"{mg:.2g}", pos="right", size=FINE)
    glass(c, 1.35, 3.1, 1.7, 2.6, 0.75)
    words(c, 1.35, 2.6, "0.2 litres")


THM = rows("E2/tap-rennes-2025/extract/trihalomethanes.csv")


@figure("e2-09-problem-thm", size=(FULL, 2.95), kind="graph",
        alt="Fifteen columns in order of time, in micrograms in a litre. A dashed line marks the limit of 100. Three columns reach 80, 73 and 60, one is zero, and most others lie between 9 and 32. In the high columns the part with bromine is by far the larger one.")
def fifteen(c):
    page(c, FULL, 2.95)
    p = Plot(c, (1.35, 1.2, 10.6, 6.5), (0, 16), (0, 110))
    p.axes((), range(0, 101, 25), "", "µg/L")
    words(c, 6.0, 0.35, "samples of 2025, in the order of time")
    for k, r in enumerate(THM, 1):
        cl, total = float(r["trichloromethane_ug_per_L"]), float(r["sum_of_four_ug_per_L"])
        for a, b, color in ((0, cl, GREEN), (cl, total, "#B45309")):
            if b > a:
                c.polygon([p.at(k - 0.33, a), p.at(k + 0.33, a), p.at(k + 0.33, b), p.at(k - 0.33, b)], color=color, fill=tint(color, 0.5), width=0.8)
        words(c, p.at(k, 0)[0], 0.88, str(k), size=FINE)
    p.level(100, color=STUFF)
    a, b = p.at(16, 100)
    lines(c, a + 0.12, b + 0.22, ("the French", "limit"), 0.44, color=STUFF, size=FINE)
    for y, color, text in ((4.1, "#B45309", ("three molecules", "with bromine")), (2.8, GREEN, ("trichloro-", "methane"))):
        c.polygon([(10.85, y - 0.15), (11.15, y - 0.15), (11.15, y + 0.15), (10.85, y + 0.15)], color=color, fill=tint(color, 0.5), width=0.8)
        lines(c, 11.25, y + 0.2, text, 0.44, size=FINE)
