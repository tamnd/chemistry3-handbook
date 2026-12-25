"""E2, Chapter 10: the graphs. The factory of Minamata, fish in shops, the uses of mercury, the children of Flint, two numbers for lead,
the wells of Bangladesh, the ice of Greenland, lead in the body, three falls, and two problems."""

from _e2_10 import (
    BACK,
    BLOOD,
    COMPUTED,
    FINE,
    FISH,
    FULL,
    GREY,
    ICE,
    INK,
    SOIL,
    STUFF,
    WATER,
    Ladder,
    Plot,
    figure,
    lines,
    math,
    np,
    page,
    sign,
    tint,
    words,
)


def bar(c, x0, y0, x1, y1, color, k=0.35, width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=tint(color, k), width=width)


@figure("e2-10-time-line-minamata", size=(FULL, 3.5), kind="graph",
        alt="Above, tonnes of acetaldehyde in a year with three dots: 210 in 1932, 6000 in 1951 and 45,245 in 1960, joined by thin lines. Below, a line of years with events: 1956 first patients and the finding fish and a heavy metal, 1959 organic mercury named and a plant for waste water opened, 1968 the mercury stops, 1974 to 1990 the mud is dug out or covered, 1997 the net comes down.")
def minamata(c):
    page(c, FULL, 3.5)
    frame = (1.9, 4.2, 12.9, 8.0)
    p = Plot(c, frame, (1930, 2000), (0, 50))
    p.axes((), (0, 10, 20, 30, 40, 50), "", "thousand tonnes of acetaldehyde in a year")
    x, y = (1932, 1951, 1960), (0.21, 6.0, 45.245)
    p.points(x, y, tint(GREY, 0.3), 0.8)
    p.dots(x, y, 2.8, INK)
    p.text(1933.5, 3.2, "210 t", pos="right", size=FINE)
    p.text(1949.8, 9.0, "6000 t", pos="left", size=FINE)
    p.text(1958.5, 45.2, "45,245 t", pos="left", size=FINE)
    p.upright(1968.4, color=STUFF)
    p.text(1969.3, 30, "May 1968:", STUFF, pos="right", size=FINE)
    p.text(1969.3, 25.5, "the process is given up", STUFF, pos="right", size=FINE)
    at = lambda t: p.at(t, 0)[0]
    for t in range(1930, 2001, 10):
        c.segment((at(t), 4.1), (at(t), 4.2), color=INK, width=0.6)
        words(c, at(t), 3.85, str(t), size=FINE)
    c.segment((at(1974), 3.2), (at(1990.99), 3.2), color=SOIL, width=6.0)
    words(c, at(1982.5), 2.75, "1974 to 1990: mud is", SOIL, size=FINE)
    words(c, at(1982.5), 2.33, "dug out or covered", SOIL, size=FINE)
    for t, low, texts, pos in ((1956.5, 2.7, ("1956: first patients;", "``a heavy metal, with fish''"), "left"), (1959.9, 1.2, ("1959: an organic compound of mercury", "is named; a plant for waste water opens"), "left"), (1997.6, 1.2, ("1997: the last", "net comes down"), "left")):
        c.segment((at(t), 3.45), (at(t), low - 0.35), color=GREY, width=0.8)
        c.point((at(t), 3.45), color=STUFF, r=2.2)
        for k, s in enumerate(texts):
            words(c, at(t) - 0.12, low - 0.42 * k, s, pos=pos, size=FINE)


@figure("e2-10-step-by-step-up", size=(FULL, 2.9), kind="graph",
        alt="Ten kinds of fish and shellfish on a scale of powers of ten, in milligrams of mercury for each kilogram: scallop 0.003, shrimp 0.009, sardine 0.013, salmon 0.022, trout 0.071, cod 0.111, albacore tuna 0.35, grouper 0.448, shark 0.979, swordfish 0.995.")
def steps(c):
    page(c, FULL, 2.9)
    ax = Ladder(c, 3.2, 12.6, 1.25, -3, 0.1)
    c.segment((3.2, 1.25), (12.6, 1.25), color=INK, width=0.9)
    for v, name in ((0.001, "0.001"), (0.01, "0.01"), (0.1, "0.1"), (1, "1")):
        x = ax.x(v)
        c.segment((x, 1.16), (x, 1.25), color=INK, width=0.7)
        c.segment((x, 1.25), (x, 7.1), color=tint(GREY, 0.7), width=0.5, layer=BACK)
        words(c, x, 0.91, name, size=FINE)
    words(c, 7.9, 0.35, "mercury in the fresh fish, mg/kg")
    for k, (name, v) in enumerate(FISH):
        y = 1.65 + 0.58 * k
        words(c, 3.0, y, name, pos="left", size=FINE)
        c.segment((3.2, y), (ax.x(v), y), color=tint(STUFF, 0.5), width=1.6)
        c.point((ax.x(v), y), color=STUFF, r=2.8)
        low = v < 0.3
        words(c, ax.x(v) + (0.22 if low else -0.22), y + (0 if low else 0.25), f"{v:g}", pos="right" if low else "left", size=FINE)


USES = (("making mercury itself", 413), ("silver", 365), ("chemicals", 179), ("gold, large works", 135), ("electrical devices", 103), ("gold, small groups by hand", 86), ("caustic soda", 72))


@figure("e2-10-mercury-through-the-years", size=(FULL, 3.2), kind="graph",
        alt="Seven bars in thousand tonnes: making mercury itself 413, silver 365, chemicals 179, gold in large works 135, electrical devices 103, gold by small groups 86, caustic soda 72. Below, one long bar shows where the 1540 thousand tonnes went first: 470 into the air, 1070 to land and water.")
def uses(c):
    page(c, FULL, 3.2)
    x0, s = 4.9, 7.2 / 413
    for k, (name, v) in enumerate(USES):
        y = 7.55 - 0.68 * k
        bar(c, x0, y - 0.22, x0 + s * v, y + 0.22, STUFF)
        words(c, x0 - 0.2, y, name, pos="left", size=FINE)
        words(c, x0 + s * v + 0.15, y, str(v), pos="right", size=FINE)
    c.segment((x0, 3.05), (x0, 7.9), color=INK, width=0.8)
    words(c, 0.4, 2.5, "all of it, 1540 thousand tonnes:", pos="right")
    k = 12.6 / 1540
    for a, v, color, what, text in ((0.4, 470, "#4F6D8F", "air", "470 into the air"), (0.4 + 470 * k, 1070, SOIL, "soil", "1070 to land and water")):
        bar(c, a, 1.0, a + v * k, 1.95, color, 0.7)
        sign(c, what, a + 0.45, 1.47, 0.26)
        words(c, a + 0.85, 1.47, text, color, pos="right", size=FINE)
    words(c, 6.7, 0.5, "thousand tonnes, from the beginning until 2010; an estimate", GREY, size=FINE)


GROUPS = (("all of Flint", 2.4, 4.9), ("much lead in the water", 4.0, 10.6), ("outside of Flint", 0.7, 1.2))


@figure("e2-10-children-before-and-after", size=(FULL, 2.8), kind="graph",
        alt="Bars in percent for three groups of children, before and after the switch. All of Flint 2.4 and 4.9, the wards with much lead in the water 4.0 and 10.6, outside of Flint 0.7 and 1.2.")
def children(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.3, 1.45, 12.9, 6.4), (0, 3), (0, 12))
    p.axes((), (0, 3, 6, 9, 12), "", r"percent of the children with 5 µg/dL or more")
    for k, (name, a, b) in enumerate(GROUPS):
        for j, (v, color, t) in enumerate(((a, GREY, "before"), (b, STUFF, "after"))):
            u0, base = p.at(k + 0.17 + 0.34 * j, 0)
            u1, top = p.at(k + 0.47 + 0.34 * j, v)
            bar(c, u0, base, u1, top, color, 0.6 if j == 0 else 0.35)
            words(c, (u0 + u1) / 2, top + 0.24, f"{v:.1f}", size=FINE)
            words(c, (u0 + u1) / 2, 1.13, t, color if j else INK, size=FINE)
        words(c, p.at(k + 0.49, 0)[0], 0.55, name)


@figure("e2-10-two-kinds-of-number", size=(FULL, 2.1), kind="graph",
        alt="A scale of lead in tap water from 0 to 20 micrograms in a litre. At 0 stands the goal, from doctors: no amount without harm is known. At 15 stands the action level, from engineers: what works with old pipes can reach. Between them lies a stripe with the words less is better.")
def kinds(c):
    page(c, FULL, 2.1)
    x = lambda v: 1.4 + 10.6 * v / 20
    y = 2.35
    for k in range(60):
        a, b = x(15 * k / 60), x(15 * (k + 1) / 60)
        c.polygon([(a, y), (b, y), (b, y + 0.5), (a, y + 0.5)], color=None, fill=tint(STUFF, 0.97 - 0.5 * k / 60), layer=BACK)
    c.segment((x(0), y), (x(20), y), color=INK, width=0.9)
    for v in range(0, 21, 5):
        c.segment((x(v), y - 0.09), (x(v), y), color=INK, width=0.7)
        words(c, x(v), y - 0.36, str(v), size=FINE)
    words(c, x(10), 1.35, "lead in tap water, µg/L")
    words(c, x(7.5), y + 0.25, "less is better", STUFF, size=FINE)
    for v, name, text, color in ((0, "the goal", ("What harms?", "No amount without harm is known."), COMPUTED), (15, "the action level", ("What can be reached?", "Above it the works must act."), STUFF)):
        c.segment((x(v), y), (x(v), y + 1.0), color=color, width=1.6)
        left = v == 0
        a = x(v) - (0.1 if left else 0)
        for j, s in enumerate((name, *text)):
            words(c, a if left else x(20) + 0.6, y + 2.3 - 0.46 * j, s, color if j == 0 else INK, pos="right" if left else "left", **({} if j == 0 else {"size": FINE}))
    words(c, 6.7, 0.5, "15 is no border between healthy and ill.", GREY, size=FINE)


CLASSES = ("0 to 10", "10 to 50", "50 to 100", "100 to 150", "150 to 200", "200 to 250", "250 to 300", "more")
Y2000 = (57.9, 17.1, 8.9, 4.2, 2.9, 2.1, 1.8, 5.1)
Y2009 = (68.0, 18.7, 7.2, 1.4, 1.4, 1.1, 0.4, 1.8)


@figure("e2-10-people-above-the-limit", size=(FULL, 3.1), kind="graph",
        alt="Pairs of bars for the surveys of 2000 and 2009, in eight classes of arsenic in micrograms per litre. 0 to 10: 57.9 and 68.0 percent. 10 to 50: 17.1 and 18.7. 50 to 100: 8.9 and 7.2. Each class above holds less than 6 percent. Two dashed marks stand at 10 and at 50.")
def people(c):
    page(c, FULL, 3.1)
    p = Plot(c, (1.3, 1.6, 12.9, 7.0), (0, 8), (0, 75))
    p.axes((), (0, 20, 40, 60), "", "percent of the samples")
    for k, name in enumerate(CLASSES):
        for j, (v, color) in enumerate(((Y2000[k], GREY), (Y2009[k], STUFF))):
            u0, base = p.at(k + 0.12 + 0.38 * j, 0)
            u1, top = p.at(k + 0.5 + 0.38 * j, v)
            bar(c, u0, base, u1, top, color, 0.6 if j == 0 else 0.35)
            words(c, (u0 + u1) / 2 - (0.08 if j == 0 else -0.03), top + 0.22, f"{v:g}", INK if j else "mutedtext", size="scriptsize")
        words(c, p.at(k + 0.5, 0)[0], 1.25, name, size="scriptsize")
    words(c, 7.1, 0.65, "arsenic in the drinking water of a home, µg/L")
    for k, name in ((1, "10, World Health Organization"), (2, "50, limit of the country")):
        p.upright(k, 0, 71 if k == 1 else 56, color=COMPUTED)
        p.text(k + 0.07, 73 if k == 1 else 53, name, COMPUTED, pos="right", size=FINE)
    for j, (name, color) in enumerate((("survey of 2000", GREY), ("survey of 2009", STUFF))):
        u, v = p.at(5.2, 40 - 7 * j)
        bar(c, u, v - 0.15, u + 0.4, v + 0.15, color, 0.6 if j == 0 else 0.35)
        words(c, u + 0.55, v, name, pos="right", size=FINE)


@figure("e2-10-lead-in-greenland-ice", size=(FULL, 3.0), kind="graph",
        alt="Lead in the ice in nanograms per kilogram from 1772 to 2002. About 10 until 1860, then a rise to 128 around 1912, a valley of 43 around 1932, a second hill with 238 around 1967, and a fall to 21 around 1992. Marks: much coal is burned, from about 1860. Lead in petrol, from the early 1920s.")
def ice(c):
    page(c, FULL, 3.0)
    p = Plot(c, (1.5, 1.25, 12.9, 6.7), (1765, 2008), (0, 250))
    p.axes(range(1780, 2001, 40), (0, 50, 100, 150, 200, 250), "year in which the snow fell", "lead in the ice, ng/kg")
    x, y = zip(*ICE, strict=True)
    p.points(x, y, tint(STUFF, 0.5), 0.8)
    p.dots(x, y, 2.0, STUFF)
    for a, b, h, text in ((1860, 1920, 172, "coal"), (1922, 1985, 250, "petrol with lead")):
        u, v = p.at(a, h)
        w = p.at(b, h)[0]
        c.arrow((u, v), (w, v), color=GREY, width=1.1)
        c.segment((u, v - 0.12), (u, v + 0.12), color=GREY, width=1.1)
        words(c, (u + w) / 2, v + 0.3, text, size=FINE)
    p.text(1800, 28, "about 10", size=FINE)
    p.text(1908, 141, "128", pos="center", size=FINE)
    p.text(1971, 238, "238", pos="right", size=FINE)
    p.text(1994, 40, "21", pos="center", size=FINE)


@figure("e2-10-where-lead-sits", size=(FULL, 2.9), kind="graph",
        alt="Left, two bars: in an adult 94 percent of the lead of the body is in the bones, in a child 73 percent. Right, the lead in the blood of people who stopped working with lead, against years: it falls quickly to about 70 percent in the first months, then slowly, and about half of it is still there after 3 years. The three parts are 22 percent with 34 days, 28 percent with 1.2 years, 50 percent with 13 years.")
def bone(c):
    page(c, FULL, 2.9)
    for k, (name, v) in enumerate((("adult", 94), ("child", 73))):
        x = 0.7 + 1.9 * k
        h = 4.6
        bar(c, x, 1.4, x + 1.55, 1.4 + h * v / 100, GREY, 0.7)
        bar(c, x, 1.4 + h * v / 100, x + 1.55, 1.4 + h, STUFF, 0.35)
        words(c, x + 0.775, 1.4 + h * v / 200 + 0.46, "bones")
        words(c, x + 0.775, 1.4 + h * v / 200, f"{v}")
        words(c, x + 0.775, 1.4 + h * v / 200 - 0.42, "percent", size=FINE)
        words(c, x + 0.775, 1.05, name)
    words(c, 2.42, 6.35, "the rest of the body", STUFF, size=FINE)
    words(c, 0.6, 6.95, "Where is the lead?", pos="right")
    p = Plot(c, (6.1, 1.25, 12.9, 6.0), (0, 10), (0, 100))
    p.axes(range(0, 11, 2), (0, 25, 50, 75, 100), "years after the work with lead has ended", "")
    words(c, 5.4, 6.95, "Lead in the blood, percent of the first value", pos="right")
    parts = ((50, 13.0), (28, 1.2), (22, 34 / 365.25))
    f = lambda t, n: sum(a * 0.5 ** (np.asarray(t) / h) for a, h in parts[:n])
    t = np.linspace(0, 10, 500)
    low = np.zeros_like(t)
    for n, (color, k) in enumerate(((GREY, 0.6), (SOIL, 0.6), (STUFF, 0.5)), 1):
        up = f(t, n)
        c.polygon([p.at(a, b) for a, b in zip(t, up, strict=True)] + [p.at(a, b) for a, b in zip(t[::-1], low[::-1], strict=True)], color=None, fill=tint(color, k), layer=BACK)
        low = up
    p.points(t, f(t, 3), INK, 1.6)
    p.text(5.0, 18, "50 percent, half gone after 13 years", size=FINE)
    p.show("28 percent, 1.2 years", (3.7, 72), 0.9, 57, pos="right", size=FINE, gap=0)
    p.show("22 percent, 34 days", (3.7, 88), 0.06, 85, pos="right", size=FINE, gap=0)


@figure("e2-10-petrol-and-blood", size=(FULL, 3.1), kind="graph",
        alt="Shares of the first point, on a scale in which each step is a factor of ten, from 1965 to 2020. Lead in petrol falls from 1 in 1973 to 0.01 in 1995. Lead in the blood of children falls from 1 around 1978 to 0.04 around 2019. Lead in the ice falls from 1 around 1967 to about 0.09 around 1992 and stays near 0.1.")
def three(c):
    page(c, FULL, 3.1)
    p = Plot(c, (1.6, 1.25, 11.0, 7.0), (1963, 2022), (-2.15, 0.1))
    p.axes(range(1970, 2021, 10), (), "year", "share of the first point")
    for k, name in ((0, "1"), (-1, r"$\frac{1}{10}$"), (-2, r"$\frac{1}{100}$")):
        v = p.at(0, k)[1]
        c.segment((1.51, v), (1.6, v), color=INK, width=0.6)
        c.segment((1.6, v), (11.0, v), color=tint(GREY, 0.75), width=0.5, layer=BACK)
        c.text((1.44, v), name, pos="left", gap=0)
    late = [(x, y) for x, y in ICE if x > 1966]
    for data, color, hollow in ((late, WATER, False), (BLOOD, STUFF, False), (((1973.5, 200000), (1995.5, 2000)), INK, False)):
        x, y = zip(*data, strict=True)
        y = np.log10(np.array(y) / y[0])
        p.points(x, y, tint(color, 0.4), 0.9)
        p.dots(x, y, 2.4, color, hollow)
    p.text(1996.5, -1.93, "petrol", INK, pos="right")
    p.text(2003, -0.82, "ice of Greenland", WATER, pos="right")
    p.text(2012.5, -1.13, "blood of children", STUFF, pos="right")


PETROL = ((100, 15.0), (80, 12.6), (60, 10.2), (40, 7.8), (20, 5.4))


@figure("e2-10-problem-petrol", size=(3.6, 2.7), kind="graph",
        alt="Lead in blood in micrograms per decilitre against tons of lead in petrol. Five open rings on a line that rises: 20 and 5.4, 40 and 7.8, 60 and 10.2, 80 and 12.6, 100 and 15.0.")
def petrol(c):
    page(c, 3.6, 2.7)
    p = Plot(c, (1.3, 1.25, 8.7, 6.0), (0, 110), (0, 16))
    p.axes(range(0, 101, 20), range(0, 17, 4), "lead sold in petrol, thousand tons a year", "lead in the blood, µg/dL")
    p.dots(*zip(*PETROL, strict=True), 2.6, INK, hollow=True)
    p.text(108, 1.2, "invented", GREY, pos="left", size=FINE)


@figure("e2-10-problem-two-lines", size=(FULL, 2.8), kind="graph",
        alt="Points lost in the score against lead in the blood from 0 to 30 micrograms per decilitre. Two lines start at 2.4 with no loss and meet at 30 with 6.9 points lost. The bent line loses 3.9 points up to 10 already, the straight line 1.9.")
def two(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.4, 1.25, 11.3, 6.1), (0, 32), (0, 8))
    p.axes(range(0, 31, 5), range(0, 9, 2), "lead in the blood, µg/dL", "points lost in the score")
    b = 6.9 / math.log(30 / 2.4)
    p.curve(lambda x: b * np.log(x / 2.4), 2.4, 30, STUFF, 1.9)
    p.curve(lambda x: 6.9 * (x - 2.4) / 27.6, 2.4, 30, COMPUTED, 1.6, dash="dashed")
    p.dots((2.4, 30), (0, 6.9), 2.8, INK)
    p.upright(10, 0, b * math.log(10 / 2.4), GREY, 0.8, dash="dotted")
    p.text(9.6, 4.3, "3.9", STUFF, pos="left", size=FINE)
    p.text(13.0, 5.3, "bent", STUFF, pos="left")
    p.text(19.0, 3.4, "straight", COMPUTED, pos="right")
    p.text(30.6, 6.9, "30 µg/dL:", pos="right", size=FINE)
    p.text(30.6, 6.15, "6.9 points", pos="right", size=FINE)
    p.text(1.9, 0.5, "2.4", pos="left", size=FINE)
