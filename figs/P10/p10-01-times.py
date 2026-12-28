"""P10, Chapter 1: the plots of section 5, the years, the rules, the wrong picture, the problems and the summary."""

import math
import random

from _p10_fog import (
    ALPHA,
    BACK,
    BETA,
    DAUGHTER,
    FILL,
    GAMMA,
    GREY,
    INK,
    LAMP,
    MARK,
    METAL,
    MOTHER,
    PALE,
    RIGHT,
    SALT,
    Plot,
    blob,
    bold,
    box,
    card,
    comma,
    cross,
    lamp,
    lead,
    lines,
    np,
    nucleus,
    page,
    tint,
    wavy,
    way,
    words,
)
from chb.figlib import FULL, figure

PLATE = "#ECE9E1"
HALF_PO = 138.376                        # days, the half-life of polonium-210 (refs/iaealivechart2026)


@figure("p10-01-polonium-fades", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A falling curve of the share that is left in percent against the days, marked as a model. Steps at one, two, three and four half-lives show 50, 25, 12.5 and 6.25 percent. A ring stands on the curve at 140 days.")
def polonium(c):
    """P10, Chapter 1, fig:fog-polonium: the still picture of interactive/polonium-fades."""
    page(c, FULL, 3.0)
    f = Plot(c, (1.5, 1.2, 12.9, 6.7), (0, 600), (0, 100))
    f.axes((0, 100, 200, 300, 400, 500, 600), (0, 25, 50, 75, 100), "days", r"polonium-210 that is left, percent")
    last = 0
    for k in range(1, 5):
        t, y = k * HALF_PO, 100 / 2**k
        f.level(y, last, t)
        f.upright(t, 0, 2 * y)
        last = t
        f.mark(t, y, r=2.2, color=MOTHER)
        if k > 1:
            f.text(t + 9, y + 5.5, ("25", "12.5", "6.25")[k - 2], pos="right")
    f.curve(lambda t: 100 * 0.5 ** (t / HALF_PO), color=MOTHER, width=2.4)
    x, y = f.at(140, 100 * 0.5 ** (140 / HALF_PO))
    c.circle((x, y), 0.2, color=DAUGHTER, width=1.8, layer=MARK)
    f.text(225, 72, "the 140 days of the lecture", pos="right", color=DAUGHTER)
    lead(c, (f.at(222, 70)[0], f.at(222, 70)[1]), (x + 0.16, y + 0.14))
    f.text(22, 97, "model", pos="right", color=MOTHER)


LADDER = (("polonium-214", 163.46e-6, "0.16 ms"), ("radon-220", 55.6, "56 s"), ("radon-222", 3.8222 * 86400, "3.8 days"), ("polonium-210", 138.376 * 86400, "138 days"),
          ("radium-226", 1600 * 31556926, "1,600 years"), ("uranium-238", 4.468e9 * 31556926, "4.5 billion years"), ("thorium-232", 1.40e10 * 31556926, "14 billion years"))


@figure("p10-01-ladder-of-half-lives", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Seven points on a scale of powers of ten in seconds. From below: polonium-214 with 0.16 milliseconds, radon-220 with 56 seconds, radon-222 with 3.8 days, polonium-210 with 138 days, radium-226 with 1600 years, uranium-238 with 4.5 billion years, thorium-232 with 14 billion years. Four thin lines mark a second, a day, a human life and the age of the Earth.")
def ladder(c):
    """P10, Chapter 1, fig:fog-ladder."""
    page(c, FULL, 3.3)
    u = lambda s: 2.8 + (math.log10(s) + 5) * 0.385
    for s, name in ((1, "a second"), (86400, "a day"), (80 * 31556926, "a human life"), (4.54e9 * 31556926, "the age of the Earth")):
        c.segment((u(s), 1.15), (u(s), 7.45), color=GREY, width=0.8, dash="dashed", layer=BACK)
        words(c, u(s), 7.85, name)
    for k, (name, s, text) in enumerate(LADDER):
        y = 1.65 + 0.88 * k
        words(c, 0.1, y, name, pos="right")
        c.segment((2.7, y), (u(s), y), color=PALE, width=0.9, layer=BACK)
        c.point((u(s), y), color=MOTHER, r=3.0)
        far = k >= 5
        words(c, u(s) + (-0.2 if far else 0.2), y + (0.0 if not far else 0.32), text, pos="left" if far else "right", halo=True)
    c.segment((2.7, 1.15), (12.6, 1.15), color=INK, width=0.8)
    for e in range(-4, 21, 4):
        c.segment((u(10.0**e), 1.06), (u(10.0**e), 1.15), color=INK, width=0.6)
        words(c, u(10.0**e), 0.78, f"10$^{{{e}}}$" if e else "1", size="footnotesize")
    words(c, 7.0, 0.28, "half-life in seconds, each step ten thousand times longer")


@figure("p10-01-warm-all-day", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A straight line of the heat of one gram of radium in kilojoules against the days, up to 900 kilojoules after a year. A dashed line at 570 kilojoules is the heat of a tea light. The two meet at 231 days.")
def warm(c):
    """P10, Chapter 1, fig:fog-warm."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.6, 1.2, 12.9, 5.75), (0, 365), (0, 1000))
    f.axes((0, 60, 120, 180, 240, 300, 360), (0, 250, 500, 750, 1000), "days", "heat in kJ", fy=comma)
    f.curve(lambda t: 2.466 * t, color=MOTHER, width=2.4, n=2)
    f.level(570, color=LAMP, width=1.4)
    f.text(5, 640, "all the heat in a tea light", pos="right", color=LAMP)
    f.text(290, 830, "radium, 1 g", pos="left", color=MOTHER)
    t = 570 / 2.466
    f.upright(t, 0, 570)
    f.mark(t, 570, r=2.8, color=INK)
    f.text(t + 5, 90, "after 231 days", pos="right")


@figure("p10-01-check-half-of-what", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Open rings on a falling curve of an activity against the day. The first ring is at day 2 with 720. Others are at day 5 with 509, day 8 with 360, day 11 with 255, day 14 with 180, day 17 with 127 and day 20 with 90.")
def half_of_what(c):
    """P10, Chapter 1, fig:fog-check-half."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.6, 1.2, 12.9, 5.75), (0, 24), (0, 800))
    f.axes(range(0, 25, 2), (0, 90, 180, 360, 540, 720), "day", "activity")
    for y in (90, 180, 360, 540, 720):
        f.level(y, color=PALE, dash="solid", width=0.7)
    for x in range(2, 25, 2):
        f.upright(x, 0, 760, color=PALE, dash="solid", width=0.6)
    act = lambda t: 720 * 0.5 ** ((t - 2) / 6)
    f.curve(act, 2, 23, color=MOTHER, width=1.8)
    for d in (2, 5, 8, 11, 14, 17, 20):
        f.mark(d, act(d), r=3.0, color=MOTHER, hollow=True)
    words(c, 12.9, 5.95, "invented", pos="left", color=GREY)


@figure("p10-01-years-of-learning", size=(FULL, 3.4), aspect="auto", kind="story",
        alt="A line of years from 1896 to 1941. Above it, what was printed about harm: 1903 burns in a thesis, 1904 the book of Rutherford, 1934 a handbook for work with radium, 1941 a handbook for the painting trade. Below it, what happened: 1896 the first plates, 1917 the dial factory opens, 1926 the brush leaves the mouth, 1928 the settlement, 1934 Marie Curie dies.")
def years(c):
    """P10, Chapter 1, fig:fog-years."""
    page(c, FULL, 3.4)
    x = lambda y: 0.75 + (y - 1896) * 0.262
    m = 4.3
    c.segment((0.3, m), (13.3, m), color=INK, width=2.0)
    for y in range(1900, 1941, 10):
        c.segment((x(y), m - 0.12), (x(y), m + 0.12), color=INK, width=1.0)
        words(c, x(y) + 0.1, m - 0.32, str(y), size="footnotesize", pos="right")
    words(c, 0.1, 8.25, bold("printed about harm"), pos="right", color=MOTHER)
    words(c, 0.1, 0.35, bold("what happened"), pos="right", color=DAUGHTER)
    up = ((1903, 5.6, ["1903: a thesis", "tells of burns"], -1), (1904, 6.9, ["1904: the book", "of Rutherford"], 1), (1934, 5.6, ["1934: a handbook", "for work with radium"], -1), (1941, 6.9, ["1941: one for the", "painting of dials"], -1))
    for y, h, text, side in up:
        c.point((x(y), m), color=MOTHER, r=3.0)
        c.segment((x(y), m), (x(y), h + 0.55), color=MOTHER, width=1.0)
        lines(c, x(y) + side * 0.12, h + 0.35, text, pos="right" if side > 0 else "left")
    down = ((1896, 3.2, ["1896: the", "first plates"], 1), (1917, 3.2, ["1917: the factory", "for dials begins"], -1), (1926, 2.0, ["about 1926: the brush", "leaves the mouth"], -1), (1928, 3.2, [], 1), (1934, 3.2, ["1934: Marie", "Curie dies"], 1))
    for y, h, text, side in down:
        c.point((x(y), m), color=DAUGHTER, r=3.0, hollow=True)
        c.segment((x(y), m - 0.08), (x(y), h - 0.55 if y != 1928 else 1.0), color=DAUGHTER, width=1.0)
        lines(c, x(y) + side * 0.12, h - 0.1, text, pos="right" if side > 0 else "left")
    lines(c, x(1928) + 0.12, 1.05, ["1928: money, but the", "company admits no fault"])


@figure("p10-01-then-and-now", size=(FULL, 3.2), aspect="auto", kind="story",
        alt="Five rows with an arrow from a harm to a rule. The tube in the pocket: time, distance, shielding. The brush in the mouth: nothing goes into the mouth. Gas in the air of the shed: open work under a hood. Nobody measured: workers carry a meter. The knowledge stayed in one house: workers must be told.")
def then_and_now(c):
    """P10, Chapter 1, fig:fog-then."""
    page(c, FULL, 3.2)
    words(c, 0.4, 7.7, bold("What went wrong"), pos="right")
    words(c, 7.6, 7.7, bold("The rule"), pos="right")
    rows = (("a tube in the pocket", "time, distance, shielding"), ("a brush in the mouth", "nothing goes into the mouth"), ("gas in the air of the shed", "open work under a hood"),
            ("nobody measured", "workers carry a meter"), ("the knowledge stayed in one house", "workers must be told"))
    for k, (a, b) in enumerate(rows):
        y = 6.55 - 1.4 * k
        card(c, 0.15, y - 0.5, 6.4, y + 0.5, color=DAUGHTER, fill="white")
        words(c, 0.4, y, a, pos="right")
        way(c, (6.55, y), (7.2, y), color=GREY)
        card(c, 7.35, y - 0.5, 13.3, y + 0.5, color=RIGHT, fill=tint(RIGHT, 0.9))
        words(c, 7.6, y, b, pos="right")


@figure("p10-01-error-stored-light", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Left, crossed out in red, a jar that light flows into from the Sun and out of at a tap at the bottom. Right, sixteen atoms in a square. Three of them have become open rings, and each of these has sent out one ray. The others are full discs.")
def stored_light(c):
    """P10, Chapter 1, fig:fog-error-store."""
    page(c, FULL, 2.8)
    c.path([(1.6, 5.2), (1.6, 1.5), (4.6, 1.5), (4.6, 5.2)], color=GREY, width=2.2)
    box(c, 1.66, 1.56, 4.54, 4.1, fill=tint("#F2B705", 0.55), layer=BACK)
    lamp(c, 3.1, 6.4, 0.26)
    for dx in (-0.45, 0, 0.45):
        way(c, (3.1 + dx, 5.75), (3.1 + dx, 4.4), color=LAMP, width=1.4)
    c.path([(4.6, 1.95), (5.3, 1.95)], color=GREY, width=4.0)
    for dy in (-0.45, 0, 0.45):
        way(c, (5.4, 1.95 + 0.3 * dy), (6.2, 1.95 + dy), color=LAMP, width=1.3)
    cross(c, 3.1, 3.6, 1.7, width=3.6)
    words(c, 3.5, 0.75, "a jar of light, filled and poured")
    c.segment((6.75, 0.5), (6.75, 6.7), color=PALE, width=1.0)
    gone = {(1, 0): 200, (3, 2): 20, (0, 3): 130}
    for i in range(4):
        for j in range(4):
            x, y = 8.7 + 0.95 * i, 2.1 + 1.05 * j
            if (i, j) in gone:
                nucleus(c, x, y, 0.26, "", new=True)
                a = math.radians(gone[i, j])
                far = 0.95 if (i, j) != (1, 0) else 0.85
                if (i, j) == (1, 0):
                    a = math.radians(-100)
                way(c, (x + 0.36 * math.cos(a), y + 0.36 * math.sin(a)), (x + far * math.cos(a), y + far * math.sin(a)), color=ALPHA, width=1.8)
            else:
                nucleus(c, x, y, 0.26, "")
    words(c, 10.1, 0.75, "atoms change one by one")


def key(x, y, s=1.0):
    """The outline of a key that lies along x, with its bow at the left."""
    bow = [(x - 0.95 * s + 0.62 * s * math.cos(t), y + 0.62 * s * math.sin(t)) for t in np.linspace(math.radians(15), math.radians(345), 60)]
    shaft = [(-0.33, -0.15), (0.75, -0.15), (0.75, -0.5), (0.98, -0.5), (0.98, -0.15), (1.2, -0.15), (1.2, -0.6), (1.48, -0.6), (1.48, 0.15), (-0.33, 0.15)]
    return bow + [(x + s * u, y + s * v) for u, v in shaft]


@figure("p10-01-problem-two-plates", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two developed plates, each with a black patch. Left, inside the patch, the round shape of a coin that is only a little less black than the rest. Right, the shape of a key in white with sharp edges.")
def two_plates(c):
    """P10, Chapter 1, fig:fog-problem-plates."""
    page(c, FULL, 2.4)
    for x0, seed in ((0.9, 4), (7.4, 12)):
        box(c, x0, 0.95, x0 + 5.2, 5.75, fill=PLATE, color=GREY, width=0.9, layer=BACK)
        c.polygon(blob(x0 + 2.6, 3.35, 2.15, 1.95, seed, rough=0.04), fill="#1B1B1E", color=None, layer=FILL)
    c.circle((3.5, 3.35), 1.0, color=None, fill="#48484E", layer=FILL)
    c.polygon(key(9.95, 3.4, 1.0), fill=PLATE, color=None, layer=FILL)
    c.circle((8.75, 3.4), 0.2, color=None, fill="#1B1B1E", layer=MARK)
    words(c, 3.5, 0.45, "the plate with the coin")
    words(c, 10.0, 0.45, "the plate with the key")


@figure("p10-01-problem-how-many-grains", size=(FULL, 2.65), aspect="auto", kind="drawing",
        alt="Left, a crust with 10 milligrams of uranium over one square centimetre of plate, with black paper between. Half of the arrows go up and half go down, and only one of those that go down reaches the plate. Right, the plate from above, with one grain in ten black. The four guesses are written beside it.")
def many_grains(c):
    """P10, Chapter 1, fig:fog-problem-grains."""
    c.view(0, 2.54 * FULL, 0.5, 0.5 + 2.54 * 2.65)
    c.polygon([(0.6, 3.6), (0.7, 4.35), (1.4, 4.7), (2.6, 4.6), (3.8, 4.75), (4.7, 4.4), (4.8, 3.6)], fill=tint(SALT, 0.35), color="#8A7A14", width=0.9, layer=FILL)
    box(c, 0.6, 2.35, 4.8, 2.55, fill="#111111", color="#111111", width=0.6)
    box(c, 0.6, 1.55, 4.8, 1.95, fill=PLATE, color=GREY, width=0.9)
    for k in range(5):
        x = 1.0 + 0.85 * k
        way(c, (x, 4.2), (x, 5.45), color=INK, width=1.2)
        way(c, (x + 0.2, 4.0), (x + 0.2, 2.0 if k == 2 else 3.75 - 0.25 * (k % 2) - 0.4), color=ALPHA if k == 2 else GREY, width=1.8 if k == 2 else 1.2)
    words(c, 2.7, 5.85, "half of the rays go up")
    words(c, 5.0, 4.15, "crust with 10 mg", pos="right")
    words(c, 5.0, 3.7, "of uranium", pos="right")
    words(c, 5.0, 2.45, "black paper", pos="right")
    words(c, 5.0, 1.75, "plate", pos="right")
    words(c, 2.7, 1.05, "1 cm")
    way(c, (2.2, 1.05), (0.65, 1.05), color=GREY, width=1.0)
    way(c, (3.2, 1.05), (4.75, 1.05), color=GREY, width=1.0)
    rng = random.Random(5)
    marked = set(rng.sample(range(100), 10))
    box(c, 9.1, 3.1, 12.9, 6.9, fill=PLATE, color=GREY, width=0.9, layer=BACK)
    for k in range(100):
        x, y = 9.1 + 0.38 * (k % 10 + 0.5) + rng.uniform(-0.04, 0.04), 3.1 + 0.38 * (k // 10 + 0.5) + rng.uniform(-0.04, 0.04)
        c.circle((x, y), 0.1, color=GREY, fill="#111111" if k in marked else "white", width=0.6, layer=MARK)
    lines(c, 8.3, 2.55, [r"10$^{8}$ grains in 1 cm$^{2}$,", "one in ten is marked;", "one ray in ten that goes down", "reaches the plate"])


@figure("p10-01-summary-atoms-change", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three panels. Left, alpha ends in paper, beta ends in aluminium, gamma goes on. In the middle, the equation of radium-226 with 226 as 222 plus 4 and 88 as 86 plus 2. Right, a falling curve marked as a model, with steps to a half and to a quarter.")
def summary(c):
    """P10, Chapter 1, fig:fog-summary."""
    page(c, FULL, 2.5)
    for x0, x1, head in ((0.1, 4.3, "three rays"), (4.55, 8.95, "two sums"), (9.2, 13.36, "one half-life")):
        card(c, x0, 0.8, x1, 6.2, color=PALE)
        words(c, (x0 + x1) / 2, 0.38, head)
    box(c, 2.0, 1.4, 2.1, 5.6, fill="white", color=GREY, width=1.0)
    box(c, 2.95, 1.4, 3.2, 5.6, fill="#D5DAE1", color=METAL, width=1.0)
    c.segment((0.85, 4.9), (2.05, 4.9), color=ALPHA, width=2.6)
    cross(c, 2.05, 4.9, 0.13, color=ALPHA)
    c.segment((0.85, 3.5), (3.07, 3.5), color=BETA, width=2.0)
    cross(c, 3.07, 3.5, 0.13, color=BETA)
    wavy(c, (0.85, 2.1), (4.1, 2.1), width=1.6)
    for y, s, hue in ((4.9, r"$\alpha$", ALPHA), (3.5, r"$\beta$", BETA), (2.1, r"$\gamma$", GAMMA)):
        words(c, 0.5, y, s, color=hue, size="large")
    words(c, 6.75, 4.7, r"$^{226}_{\ 88}$Ra $\rightarrow$ $^{222}_{\ 86}$Rn $+$ $^{4}_{2}$He", size="large")
    words(c, 6.75, 3.2, "226 = 222 + 4")
    words(c, 6.75, 2.5, "88 = 86 + 2")
    f = Plot(c, (10.0, 1.65, 13.0, 5.4), (0, 3.4), (0, 1))
    c.segment((10.0, 1.65), (10.0, 5.6), color=INK, width=0.8)
    c.segment((10.0, 1.65), (13.0, 1.65), color=INK, width=0.8)
    for k, s in ((0, "1"), (1, r"$\frac{1}{2}$"), (2, r"$\frac{1}{4}$")):
        c.text((9.88, f.at(0, 0.5**k)[1]), s, pos="left", gap=0)
        if k:
            f.level(0.5**k, 0, k)
            f.upright(k, 0, 0.5**k)
    f.curve(lambda t: 0.5**t, color=MOTHER, width=2.2)
    f.text(1.5, 0.75, "model", color=MOTHER, pos="right")
    words(c, 11.5, 1.2, "time")
