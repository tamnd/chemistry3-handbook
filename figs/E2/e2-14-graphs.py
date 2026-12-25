"""The graphs of E2, Chapter 14: a line or a slope, both ends of a curve, lead, the limits of six places, guesses and counts, the costs of
a limit, who pays, a shared budget, late lessons, and the graphs of the problems."""

from _e2_14 import (
    BACK,
    BEST,
    COMPUTED,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    MONEY,
    RULE,
    STUFF,
    WATER,
    Ladder,
    Plot,
    figure,
    lives_a,
    lives_b,
    math,
    np,
    page,
    powers,
    tint,
    words,
)


@figure("e2-14-line-or-slope", size=(FULL, 3.0), kind="graph",
        alt="Four points at high doses. Three curves go on from them towards dose zero: a straight line, a curve with a flat piece at the start, and a curve that is steepest at the start. In the region of small doses there is a question mark.")
def line_or_slope(c):
    page(c, FULL, 3.0)
    p = Plot(c, (1.2, 1.1, 12.9, 6.8), (0, 10), (0, 10))
    p.axes(xlabel="dose of each day", ylabel="harm")
    x = np.linspace(0, 10, 300)
    a = 6.2
    straight = x
    late = np.where(x < 3.4, 0, a * ((np.clip(x, 3.4, None) - 3.4) / (a - 3.4)) ** 0.75)
    early = a * (x / a) ** 0.45
    k = x <= a
    p.room(0, 5.6, GREY, 0.93)
    for y, color, dash in ((straight, INK, "solid"), (late, COMPUTED, "dashed"), (early, MONEY, "dotted")):
        p.points(x[k], y[k], color=color, width=1.6, dash=dash)
    pts = ((6.2, 6.2), (7.4, 7.1), (8.6, 8.8), (9.6, 9.4))
    p.dots([q[0] for q in pts], [q[1] for q in pts], r=3.0, color=GREY, hollow=True)
    p.text(8.2, 5.6, "four points, invented")
    p.text(1.5, 5.7, "the first steps do most", color=MONEY)
    p.text(2.95, 1.7, "straight")
    p.text(4.4, 0.55, "a flat piece first", color=COMPUTED, pos="right")
    p.text(2.8, 8.9, "here nobody has a point")


@figure("e2-14-both-ends-of-a-curve", size=(FULL, 2.6), kind="graph",
        alt="A curve like a wide valley. On the left, with too little, the harm is high. In the middle it is low. On the right, with too much, it is high again. The names below are: too little, enough, too much.")
def both_ends(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.2, 1.2, 12.9, 5.8), (0, 10), (0, 10))
    p.axes(ylabel="harm")
    x = np.linspace(0.25, 9.9, 300)
    y = 0.5 + 9 * np.exp(-1.5 * x) + 9 * np.clip((x - 6) / 3.9, 0, None) ** 2
    p.points(x, y, color=INK, width=1.8)
    p.room(2.6, 6.6, LIFE, 0.88)
    for u, t in ((1.1, "too little"), (4.6, "enough"), (8.4, "too much")):
        words(c, *(p.at(u, 0)[0], 0.85), t)
    words(c, 7.05, 0.35, "amount in a day")
    p.text(4.6, 5.2, r"a substance that the body needs, for example salt")


@figure("e2-14-lead-without-a-line", size=(FULL, 2.7), kind="graph",
        alt="Three bars side by side on a scale of lead in the blood, from 2.4 to 10, from 10 to 20 and from 20 to 30 micrograms in a decilitre. Their heights are 0.51, 0.19 and 0.11 points for each microgram, with thin lines for the ranges.")
def lead(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.2, 1.3, 12.9, 6.0), (0, 32), (0, 0.8))
    p.axes((0, 2.4, 10, 20, 30), (0, 0.2, 0.4, 0.6, 0.8), "lead in the blood, µg in a decilitre", "points lost for each µg more")
    for a, b, m, lo, hi in ((2.4, 10, 3.9, 2.4, 5.3), (10, 20, 1.9, 1.2, 2.6), (20, 30, 1.1, 0.7, 1.5)):
        w = b - a
        q0, q1 = p.at(a, 0), p.at(b, m / w)
        c.polygon([(q0[0] + 0.05, q0[1]), (q1[0] - 0.05, q0[1]), (q1[0] - 0.05, q1[1]), (q0[0] + 0.05, q1[1])], fill=tint(STUFF, 0.45), color=STUFF, width=1.0)
        x = (a + b) / 2
        p.points((x, x), (lo / w, hi / w), color=INK, width=1.2)
        p.text(x + 0.45, m / w + 0.045, f"{m / w:.2f}", pos="right")
    p.text(1.2, 0.72, "?", color=STUFF)
    p.show("nobody measured here", (4.2, 0.755), 1.6, 0.73, pos="right")


SIX = ((50, "Bangladesh", 2019, True), (10, "World Health Organization", 1993, True), (10, "Germany; United States", "", True), (5, "Denmark", 2015, True), (1, "water companies of the Netherlands", 2015, False), (0.004, "health goal of California", "", False))
assert round(50 / 0.004) == 12500


@figure("e2-14-limits-of-six-places", size=(FULL, 2.9), kind="graph",
        alt="A scale from a thousandth to a hundred micrograms in a litre. Marks: Bangladesh 50, World Health Organization 10, Germany and the United States 10, Denmark 5, the water companies of the Netherlands below 1, the health goal of California 0.004.")
def six(c):
    page(c, FULL, 2.9)
    s = Ladder(c, 0.8, 12.9, 1.35, -3, 2)
    s.axis(label="arsenic in drinking water, µg/L", top=6.7)
    names = ("Bangladesh: 50", "World Health Organization: 10", "Germany, United States: 10", "Denmark: 5", "water companies of the Netherlands: below 1", "California, health goal: 0.004")
    for k, ((v, _, _, full), t) in enumerate(zip(SIX, names, strict=True)):
        y = 6.3 - 0.88 * k
        x = s.x(v)
        c.segment((0.8, y), (12.9, y), color=tint(GREY, 0.8), width=0.5, layer=BACK)
        c.point((x, y), color=STUFF, r=3.6, hollow=not full)
        if v < 0.1:
            words(c, x + 0.3, y, t, pos="right")
        else:
            words(c, x - 0.3, y, t, pos="left")


GUESS = (("botulism", 2, 379), ("measles", 5, 331), ("vaccination", 8, 38), ("tornado", 90, 688), ("lightning", 107, 128), ("flood", 205, 863), ("electric current", 1025, 586), ("asthma", 1886, 769), ("tuberculosis", 3690, 966), ("fire", 7380, 3814), ("drowning", 7380, 1989), ("falls", 17425, 2585), ("diabetes", 38950, 2138), ("lung cancer", 75850, 9723), ("stomach cancer", 95120, 4878), ("stroke", 209100, 10668), ("heart disease", 738000, 25900))
assert len(GUESS) == 17


@figure("e2-14-feared-and-counted", size=(FULL, 3.5), kind="graph",
        alt="Seventeen dots on two scales of powers of ten. A dashed line shows where the guess equals the count. Botulism, measles, tornado and flood lie above it. Stroke, diabetes, stomach cancer and heart disease lie far below it.")
def feared(c):
    page(c, FULL, 3.5)
    p = Plot(c, (1.6, 1.15, 13.0, 8.15), (0, 6), (1, 5.2))
    p.axes(ylabel="guessed, deaths in a year")
    powers(p, 1, 5, plain=True)
    s = Ladder(c, 1.6, 13.0, 1.15, 0, 6)
    s.axis(label="counted, deaths in a year", plain=True)
    p.points((1, 5.2), (1, 5.2), color=GREY, width=1.1, dash="dashed")
    name_at = {"botulism": (0.2, 2.76, "right"), "measles": (0.78, 2.4, "right"), "vaccination": (0.9, 1.4, "center"), "tornado": (1.88, 2.98, "left"),
               "lightning": (2.11, 1.95, "right"), "flood": (2.3, 3.12, "center"), "asthma": (3.3, 2.69, "right"), "tuberculosis": (3.68, 2.86, "right"),
               "fire": (3.95, 3.72, "right"), "drowning": (3.84, 3.18, "right"), "falls": (4.3, 3.52, "right"), "diabetes": (4.68, 3.32, "right"),
               "lung cancer": (4.88, 4.17, "center"), "stomach cancer": (5.04, 3.6, "right"), "stroke": (5.39, 3.86, "right"), "heart disease": (5.55, 4.6, "center")}
    for name, n, g in GUESS:
        c.point(p.at(math.log10(n), math.log10(g)), color=STUFF, r=2.7)
        if name in name_at:
            u, v, pos = name_at[name]
            p.text(u, v, name, size=FINE, pos=pos)
    p.text(3.15, 4.65, "guessed too many", color=GREY)
    p.text(4.7, 2.55, "guessed too few", color=GREY)


@figure("e2-14-cost-against-lives", size=(FULL, 3.2), kind="graph",
        alt="To the right the deaths avoided in a year, upwards the cost in a year. Four level bars for the limits 20, 10, 5 and 3 micrograms in a litre. The bars get longer and stand higher, and a dashed line through their middles gets steeper.")
def cost(c):
    page(c, FULL, 3.2)
    p = Plot(c, (1.5, 1.2, 12.9, 7.3), (0, 80), (0, 800))
    p.axes((0, 20, 40, 60, 80), (0, 200, 400, 600, 800), "deaths avoided in a year", "million dollars in a year")
    mid = [(0, 0)] + [((a + b) / 2, m) for _, m, a, b in RULE]
    p.points([q[0] for q in mid], [q[1] for q in mid], color=MONEY, width=1.1, dash="dashed")
    for v, m, a, b in RULE:
        p.points((a, b), (m, m), color=COMPUTED, width=4.0)
        p.text(*((b + 2, m - 24) if v == 20 else (a - 1.5, m)), f"limit {v} µg/L", pos="right" if v == 20 else "left")


HOME = (("below 100", 326.82), ("101 to 500", 162.50), ("501 to 1000", 70.72), ("1001 to 3300", 58.24), ("3301 to 10,000", 37.71), ("10,001 to 50,000", 32.37), ("50,001 to 100,000", 24.81), ("100,001 to a million", 20.52), ("more than a million", 0.86))
assert round(326.82 / 0.86) == 380


@figure("e2-14-who-pays-who-gains", size=(FULL, 3.4), kind="graph",
        alt="Nine level bars on a scale of powers of ten. The cost for a household in a year falls from 327 dollars in works for fewer than 100 people to 86 cents in works for more than a million.")
def who_pays(c):
    page(c, FULL, 3.4)
    s = Ladder(c, 4.6, 12.3, 1.3, -1, 3)
    s.axis(label="dollars for a household in a year", top=7.75)
    words(c, 4.35, 8.1, "people who share the works", pos="left")
    for k, (t, v) in enumerate(HOME):
        y = 7.4 - 0.7 * k
        words(c, 4.35, y, t, pos="left")
        x = s.x(v)
        c.polygon([(4.6, y - 0.2), (x, y - 0.2), (x, y + 0.2), (4.6, y + 0.2)], fill=tint(MONEY, 0.45), color=MONEY, width=0.8)
        words(c, x + 0.14, y, f"{int(v + 0.5)}" if v > 1 else f"{v:.2f}", pos="right", size=FINE)


@figure("e2-14-move-the-money", size=(FULL, 3.1), kind="graph",
        alt="A curve like a hill. To the right goes the money for measure A, from 0 to 10 million; the rest goes to B. The curve starts at 20 lives, reaches 47 at 5.7 million and ends at 39.")
def move(c):
    page(c, FULL, 3.1)
    p = Plot(c, (1.2, 1.25, 12.9, 7.0), (0, 10), (0, 50))
    p.axes((0, 2, 4, 6, 8, 10), (0, 10, 20, 30, 40, 50), "million for measure A; the rest goes to B", "lives saved")
    x = np.linspace(0, 10, 300)
    a, b = lives_a(x), lives_b(10 - x)
    q = lambda y: [p.at(u, v) for u, v in zip(x, y, strict=True)]
    c.polygon([p.at(0, 0), *q(a), p.at(10, 0)], fill=tint(STUFF, 0.7), color=None, layer=BACK)
    c.polygon([*q(a), *q(a + b)[::-1]], fill=tint(WATER, 0.7), color=None, layer=BACK)
    p.points(x, a, color=STUFF, width=1.0)
    p.points(x, a + b, color=INK, width=1.8)
    p.upright(BEST, 0, float(lives_a(BEST) + lives_b(10 - BEST)), color=INK)
    p.text(7.8, 17, "saved by A")
    p.text(1.5, 27, "saved by B")
    p.text(BEST, 49.4, "47 lives")


LATE = (("mercury, Minamata", 1956, 1968, "the pipe is closed"), ("DDT, United States", 1962, 1972, "nearly all uses end"), ("CFCs, the whole earth", 1974, 1987, "the treaty: one half"))


@figure("e2-14-late-lessons", size=(FULL, 2.7), kind="graph",
        alt="Three bars on a scale of years. Mercury in Minamata from 1956 to 1968, twelve years. DDT in the United States from 1962 to 1972, ten years. CFCs from 1974 to 1987, thirteen years.")
def late(c):
    page(c, FULL, 2.7)
    x = lambda t: 4.45 + (t - 1955) / 37 * 8.7
    for t in range(1955, 1991, 5):
        c.segment((x(t), 0.95), (x(t), 6.0), color=tint(GREY, 0.75), width=0.5, layer=BACK)
        words(c, x(t), 0.6, str(t), size=FINE)
    for k, (t, a, b, end) in enumerate(LATE):
        y = 5.1 - 1.6 * k
        words(c, 0.2, y, t, pos="right")
        c.polygon([(x(a), y - 0.28), (x(b), y - 0.28), (x(b), y + 0.28), (x(a), y + 0.28)], fill=tint(STUFF, 0.55), color=STUFF, width=1.0)
        words(c, (x(a) + x(b)) / 2, y, f"{b - a} years")
        words(c, x(a), y + 0.55, f"{a}: warning", size=FINE, pos="right")
        words(c, x(b) + 0.12, y - 0.0, f"{b}: {end}", size=FINE, pos="right")


@figure("e2-14-problem-two-dangers", size=(FULL, 2.9), kind="graph",
        alt="Two curves against the amount of disinfectant from 0 to 6. The cases from germs start at 100 and fall steeply. The cases from by-products rise in a straight line from 0 to 30.")
def two_dangers(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.3, 1.25, 12.9, 6.6), (0, 6), (0, 100))
    for v in range(0, 101, 10):
        c.segment(p.at(0, v), p.at(6, v), color=tint(GREY, 0.8), width=0.5, layer=BACK)
    for v in range(7):
        c.segment(p.at(v, 0), p.at(v, 100), color=tint(GREY, 0.8), width=0.5, layer=BACK)
    p.axes(range(7), (0, 20, 40, 60, 80, 100), "amount of the disinfectant", "cases in a year")
    p.curve(lambda x: 100 * np.exp(-x), color=LIFE, width=1.7)
    p.curve(lambda x: 5 * x, color=STUFF, width=1.7, dash="dashed")
    d = math.log(20)
    assert round(d, 1) == 3.0 and round(100 * math.exp(-d) + 5 * d) == 20
    p.text(1.1, 55, "from germs", pos="right")
    p.text(4.6, 32, "from by-products", pos="center")


@figure("e2-14-problem-budget", size=(FULL, 2.9), kind="graph",
        alt="Two curves of lives saved against money from 0 to 10 million. Measure A rises steeply and flattens near 40. Measure B rises slowly and reaches 20.")
def budget(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.2, 1.25, 12.9, 6.6), (0, 10), (0, 40))
    p.axes((0, 2, 4, 6, 8, 10), (0, 10, 20, 30, 40), "money for this measure, millions", "lives saved")
    p.curve(lives_a, color=STUFF, width=1.8)
    p.curve(lives_b, color=WATER, width=1.8, dash="dashed")
    p.text(5.2, 36.2, "measure A")
    p.text(5.2, 11.0, "measure B")
