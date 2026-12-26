"""The drawings of E2, Chapter 14, sections 14.1 to 14.3: two towns, four questions, a lion and a dog, three views of a dose, two people at a
table, the way from an animal to a limit, what is in a limit, dread and the unknown, a million points, and three check questions."""

from _e2_14 import (
    BACK,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    MONEY,
    SKY,
    STUFF,
    WATER,
    WET,
    Ladder,
    arrow,
    card,
    dots,
    drop,
    figure,
    glass,
    ground,
    house,
    math,
    np,
    page,
    person,
    spread,
    tint,
    views,
    well,
    words,
)


@figure("e2-14-opening-two-towns", size=(FULL, 3.2), kind="drawing",
        alt="Two towns side by side. Between them the letter with 11 micrograms in a litre. On the left the well has a cross over it and a pipe comes from behind a hill. On the right the well is open, and beside it a filter is being built.")
def two_towns(c):
    page(c, FULL, 3.2)
    for x0, x1 in ((0.1, 6.6), (6.86, 13.36)):
        c.polygon([(x0, 1.5), (x1, 1.5), (x1, 6.9), (x0, 6.9)], fill=SKY, color=None, layer=BACK)
    words(c, 3.35, 7.45, r"\textbf{Upper Linden}")
    words(c, 10.1, 7.45, r"\textbf{Lower Linden}")
    t = np.linspace(0, 1, 40)
    c.polygon([(0.1, 1.5), *[(0.1 + 2.4 * u, 1.5 + 2.3 * math.cos(math.pi / 2 * u)) for u in t]], fill=tint(LIFE, 0.5), color=LIFE, width=0.9, layer=FILL)
    for x0, x1 in ((0.1, 6.6), (6.86, 13.36)):
        ground(c, x0, x1, 1.5)
    c.segment((0.1, 1.28), (3.1, 1.28), color=WATER, width=3.2)
    words(c, 1.35, 4.35, "second well,")
    words(c, 1.35, 3.95, "behind the hill")
    well(c, 4.1, 1.5, 0.22, 1.05, shut=True)
    for x, h in ((5.35, 0.9), (6.1, 0.75)):
        house(c, x, 1.5, 0.75, h)
    well(c, 8.0, 1.5, 0.22, 1.05)
    for x, h in ((9.35, 0.8), (10.15, 0.9)):
        house(c, x, 1.5, 0.75, h)
    c.rounded_rect(11.2, 1.5, 13.0, 2.9, 0.08, color=GREY, fill="white", width=1.0, dash="dashed")
    words(c, 12.1, 2.2, "filter")
    words(c, 12.1, 3.25, "in two years")
    for x in (3.35, 10.1):
        card(c, x - 1.45, 5.35, x + 1.45, 6.55)
        words(c, x, 6.2, "arsenic")
        words(c, x, 5.72, r"\textbf{11 µg/L}", color=STUFF)
    words(c, 3.35, 0.5, "the well is closed on Thursday")
    words(c, 10.1, 0.5, "the well stays open, for two years")


@figure("e2-14-look-here-first", size=(FULL, 2.5), kind="drawing",
        alt="A row of four boxes between a drop of water with a number and an open hand of a decision. The boxes ask: how much is in it, how much gets into a person, what does this do, and what do we want to do.")
def look_here(c):
    page(c, FULL, 2.5)
    boxes = (("1", ("How much", "is in it?"), WATER), ("2", ("How much gets", "into a person?"), COMPUTED), ("3", ("What does", "that do?"), STUFF), ("4", ("What do we want,", "and who pays?"), MONEY))
    for k, (n, text, color) in enumerate(boxes):
        x = 1.75 + 3.32 * k
        c.rounded_rect(x - 1.45, 2.4, x + 1.45, 4.6, 0.15, color=color, fill=tint(color, 0.85), width=1.3)
        words(c, x, 4.2, rf"\textbf{{{n}}}", color=color)
        for i, s in enumerate(text):
            words(c, x, 3.55 - 0.48 * i, s)
        if k < 3:
            arrow(c, (x + 1.5, 3.5), (x + 1.83, 3.5))
    c.segment((0.3, 1.75), (9.85, 1.75), color=GREY, width=1.0)
    words(c, 5.07, 1.3, "science answers, with a doubt")
    c.segment((10.26, 1.75), (13.16, 1.75), color=MONEY, width=1.0)
    words(c, 11.71, 1.3, "everybody answers")
    words(c, 0.3, 5.4, r"\textbf{a number}", pos="right")
    words(c, 13.16, 5.4, r"\textbf{a decision}", pos="left")
    arrow(c, (2.2, 5.4), (11.2, 5.4), color=GREY, width=0.9)


def lion(c, x, y, s=1.0):
    """The head of a lion, about 1.5 s wide."""
    for k in range(14):
        a = 2 * math.pi * k / 14
        c.circle((x + 0.52 * s * math.cos(a), y + 0.52 * s * math.sin(a)), 0.24 * s, color="#92400E", fill="#C2703D", width=0.7)
    c.circle((x, y), 0.5 * s, color="#92400E", fill="#F0C27B", width=1.0)
    for d in (-1, 1):
        c.circle((x + 0.18 * d * s, y + 0.12 * s), 0.05 * s, color=INK, fill=INK, width=0.5)
        c.path([(x, y - 0.16 * s), (x + 0.1 * d * s, y - 0.27 * s), (x + 0.22 * d * s, y - 0.22 * s)], color=INK, width=1.0)
    c.polygon([(x - 0.1 * s, y - 0.04 * s), (x + 0.1 * s, y - 0.04 * s), (x, y - 0.17 * s)], fill=INK, color=None)


def dog(c, x, y, s=1.0):
    """A small dog that stands on (x, y) and looks to the right."""
    fur = "#D6A45C"
    for a in (-0.42, -0.26, 0.26, 0.42):
        c.segment((x + a * s, y), (x + a * s, y + 0.4 * s), color="#92703A", width=2.0)
    c.rounded_rect(x - 0.55 * s, y + 0.32 * s, x + 0.55 * s, y + 0.74 * s, 0.18 * s, color="#92703A", fill=fur, width=1.0)
    c.path([(x - 0.52 * s, y + 0.62 * s), (x - 0.75 * s, y + 0.8 * s), (x - 0.72 * s, y + 1.0 * s)], color="#92703A", width=2.0)
    c.circle((x + 0.66 * s, y + 0.92 * s), 0.25 * s, color="#92703A", fill=fur, width=1.0)
    c.polygon([(x + 0.5 * s, y + 1.12 * s), (x + 0.42 * s, y + 0.78 * s), (x + 0.6 * s, y + 0.95 * s)], fill="#92703A", color=None)
    c.circle((x + 0.72 * s, y + 0.97 * s), 0.035 * s, color=INK, fill=INK, width=0.4)
    c.circle((x + 0.9 * s, y + 0.88 * s), 0.05 * s, color=INK, fill=INK, width=0.4)


@figure("e2-14-hazard-and-risk", size=(FULL, 3.4), kind="drawing",
        alt="Two axes without numbers. Upwards: what it can do. To the right: how often you meet it. A lion in a cage stands high on the left. A small dog on a road stands low on the right. The field gets darker towards the upper right corner.")
def hazard(c):
    page(c, FULL, 3.4)
    x0, y0, x1, y1 = 1.0, 1.0, 13.1, 7.8
    n = 12
    for i in range(n):
        for j in range(n):
            u, v = (i + 0.5) / n, (j + 0.5) / n
            c.polygon([(x0 + (x1 - x0) * a / n, y0 + (y1 - y0) * b / n) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))], fill=tint(STUFF, 1 - 0.55 * u * v), color=None, layer=BACK)
    arrow(c, (x0, y0), (x1 + 0.1, y0), width=1.0)
    arrow(c, (x0, y0), (x0, y1 + 0.1), width=1.0)
    words(c, (x0 + x1) / 2, 0.5, "how often you meet it")
    words(c, x0 - 0.1, y1 + 0.45, "what it can do", pos="right")
    lion(c, 2.7, 6.0, 1.25)
    for k in range(8):
        c.segment((1.45 + 0.357 * k, 4.8), (1.45 + 0.357 * k, 7.2), color=INK, width=1.3)
    for y in (4.8, 7.2):
        c.segment((1.4, y), (4.0, y), color=INK, width=2.0)
    words(c, 4.25, 6.2, "large hazard,", pos="right")
    words(c, 4.25, 5.74, "small risk", pos="right")
    dog(c, 11.0, 1.75, 1.15)
    c.segment((9.6, 1.72), (12.6, 1.72), color=GREY, width=1.4)
    words(c, 9.4, 2.5, "small hazard,", pos="left")
    words(c, 9.4, 2.04, "not a small risk", pos="left")
    words(c, 11.3, 7.2, r"\textbf{large risk}")
    words(c, 11.3, 6.72, "a lion on the road")


@figure("e2-14-three-views-dose", size=(FULL, 2.7), kind="three-views",
        alt="Three cards. What you see: a glass of clear water. The particles: many water molecules and three red dots among them. The symbols: 11 micrograms in a litre times 2 litres, divided by 60 kilograms, is 0.37 micrograms for each kilogram in a day.")
def dose_views(c):
    page(c, FULL, 2.7)
    a, b, s = views(c, 5.7)
    glass(c, a, 1.3, 1.7, 3.0)
    words(c, a, 0.8, "clear water")
    card(c, b - 1.8, 1.3, b + 1.8, 5.3, fill=WET)
    rng = np.random.default_rng(4)
    for x, y in spread(70, b - 1.65, 1.45, b + 1.65, 5.15, seed=5, far=0.33):
        q = rng.uniform(0, 2 * math.pi)
        for t in (-0.91, 0.91):
            c.circle((x + 0.085 * math.cos(q + t), y + 0.085 * math.sin(q + t)), 0.05, color=GREY, fill="white", width=0.4)
        c.circle((x, y), 0.08, color=BLUE, fill=tint(BLUE, 0.3), width=0.4)
    dots(c, ((b - 0.95, 4.3), (b + 0.85, 3.3), (b - 0.3, 1.95)), r=3.6)
    words(c, b, 0.8, "arsenic is red")
    for y, t in ((4.9, "11 µg in 1 L"), (4.2, r"$\times$ 2 L in a day"), (3.5, r"$\div$ 60 kg")):
        words(c, s, y, t)
    c.segment((s - 1.4, 3.05), (s + 1.4, 3.05), color=INK, width=0.8)
    assert round(11 * 2 / 60, 2) == 0.37
    words(c, s, 2.55, r"\textbf{0.37 µg}")
    words(c, s, 2.05, "for each kilogram,")
    words(c, s, 1.6, "in a day")


@figure("e2-14-dose-from-a-glass", size=(FULL, 3.0), kind="drawing",
        alt="On the left a woman with eleven red drops, on the right her son with five and a half. Below the two bars of the dose: 0.37 for the woman and 0.73 for the son.")
def two_glasses(c):
    page(c, FULL, 3.0)
    for x, who, kg, litre, s in ((3.4, "woman", 60, 2.0, 1.75), (10.1, "son", 15, 1.0, 1.1)):
        card(c, x - 3.15, 0.25, x + 3.15, 7.35)
        words(c, x, 6.95, f"{who}, {kg} kg, {litre:g} L a day")
        person(c, x - 1.95, 3.1, s)
        amount = 11 * litre
        whole = int(amount / 2)
        for k in range(whole):
            drop(c, x + 0.2 + 0.48 * (k % 6), 5.45 - 0.85 * (k // 6), 0.15, color=STUFF)
        if amount / 2 - whole > 0.4:
            i = whole
            drop(c, x + 0.2 + 0.48 * (i % 6), 5.45 - 0.85 * (i // 6), 0.1, color=STUFF)
        words(c, x + 1.35, 3.55, f"{amount:g} µg in a day")
        d = amount / kg
        c.polygon([(x - 2.7, 1.45), (x - 2.7 + 7.0 * d, 1.45), (x - 2.7 + 7.0 * d, 2.15), (x - 2.7, 2.15)], fill=tint(STUFF, 0.45), color=STUFF, width=1.0)
        words(c, x - 2.7, 0.85, f"{d:.2f} µg for each kg in a day", pos="right")


@figure("e2-14-check-dose", size=(FULL, 2.6), kind="drawing",
        alt="Three cards. A woman of 60 kilograms drinks 2.0 litres with 10 micrograms in a litre. A child of 20 kilograms drinks 1.0 litre with 10 micrograms in a litre. A man of 80 kilograms drinks 1.5 litres with 20 micrograms in a litre.")
def check_dose(c):
    page(c, FULL, 2.6)
    people = ((2.3, "woman", 60, 2.0, 10, 1.45), (6.73, "child", 20, 1.0, 10, 1.0), (11.16, "man", 80, 1.5, 20, 1.55))
    dose = [cc * v / m for _, _, m, v, cc, _ in people]
    assert dose[1] > dose[2] > dose[0]
    for x, who, kg, v, cc, s in people:
        card(c, x - 2.05, 0.3, x + 2.05, 6.3)
        words(c, x, 5.85, rf"\textbf{{{who}}}")
        person(c, x - 0.95, 2.95, s)
        glass(c, x + 0.95, 2.95, 0.55 + 0.25 * v, 0.7 + 0.6 * v)
        words(c, x, 2.3, f"{kg} kg")
        words(c, x, 1.65, f"{v:.1f} L in a day")
        words(c, x, 1.0, f"{cc} µg/L")


@figure("e2-14-ladder-of-factors", size=(FULL, 3.3), kind="drawing",
        alt="A scale of powers of ten in milligrams for each kilogram. At 5 stands the level at which rats showed no harm. An arrow of a factor of ten leads to 0.5, another one to 0.05. From there the way goes to a limit of 0.15 milligrams in a litre.")
def ladder(c):
    page(c, FULL, 3.3)
    s = Ladder(c, 0.9, 12.9, 1.35, -2, 1)
    s.axis(label="dose in a day, mg for each kg of the body")
    y = 4.1
    for v, t, color in ((5, ("rats: no harm", "found at 5"), INK), (0.5, ("0.5",), GREY), (0.05, ("accepted dose:", "0.05"), COMPUTED)):
        x = s.x(v)
        c.segment((x, 1.35), (x, y), color=color, width=1.0, dash="dashed")
        c.point((x, y), color=color, r=4.0)
        for i, w in enumerate(t):
            words(c, x, y + 0.45 + 0.44 * (len(t) - 1 - i), w)
    for a, b, t in ((5, 0.5, ("$\\div$ 10", "people are not rats")), (0.5, 0.05, ("$\\div$ 10", "people differ"))):
        arrow(c, (s.x(a) - 0.18, y - 0.0), (s.x(b) + 0.18, y), color=STUFF, width=1.6)
        m = (s.x(a) + s.x(b)) / 2
        words(c, m, y - 0.42, t[0], color=STUFF)
        words(c, m, y - 0.9, t[1], size=FINE)
    assert abs(0.05 * 60 * 0.1 / 2 - 0.15) < 1e-9
    card(c, 0.4, 6.35, 13.05, 7.95)
    words(c, 6.73, 7.5, r"0.05 mg/kg $\times$ 60 kg = 3 mg; a tenth of it from water = 0.3 mg")
    words(c, 6.73, 6.85, r"0.3 mg in 2 L: the limit is \textbf{0.15 mg/L}")


@figure("e2-14-check-limit", size=(FULL, 2.6), kind="drawing",
        alt="A scale of powers of ten in milligrams for each kilogram. At 2 stands the level at which rats showed no harm. One factor of ten leads to 0.2, a second one to 0.02. A card gives the limit: 0.14 milligrams in a litre.")
def check_limit(c):
    page(c, FULL, 2.6)
    s = Ladder(c, 0.9, 12.9, 1.3, -2, 1)
    s.axis(label="dose in a day, mg for each kg of the body")
    y = 3.1
    for v, t in ((2, "rats: no harm at 2"), (0.2, "0.2"), (0.02, "0.02")):
        x = s.x(v)
        c.segment((x, 1.3), (x, y), color=GREY, width=1.0, dash="dashed")
        c.point((x, y), color=INK, r=4.0, hollow=True)
        words(c, x, y + 0.45, t)
    for a, b, t in ((2, 0.2, "from rats to people"), (0.2, 0.02, "people differ")):
        arrow(c, (s.x(a) - 0.18, y), (s.x(b) + 0.18, y), color=STUFF, width=1.6)
        words(c, (s.x(a) + s.x(b)) / 2, y - 0.42, "$\\div$ 10", color=STUFF)
        words(c, (s.x(a) + s.x(b)) / 2, y - 0.88, t, size=FINE)
    assert abs(0.02 * 70 * 0.2 / 2 - 0.14) < 1e-9
    card(c, 1.4, 4.55, 12.05, 6.15)
    words(c, 6.73, 5.7, r"0.02 mg/kg $\times$ 70 kg = 1.4 mg; a fifth from water = 0.28 mg")
    words(c, 6.73, 5.05, r"0.28 mg in 2 L: the limit is \textbf{0.14 mg/L}, or 140 µg/L")


@figure("e2-14-what-is-in-a-limit", size=(FULL, 3.0), kind="drawing",
        alt="A drop of water with the number 10 beside a stack of four layers. From below: what does it do to people, what can be measured, what can be cleaned and for how much, what else would the money do.")
def in_a_limit(c):
    page(c, FULL, 3.0)
    drop(c, 2.0, 2.9, 1.15)
    words(c, 2.0, 3.15, r"\textbf{10}")
    words(c, 2.0, 2.65, "µg/L")
    words(c, 2.0, 0.9, "one number")
    layers = (("health", "What does it do to people?", STUFF), ("method", "What can be measured?", COMPUTED), ("technique", "What can be cleaned, and for how much?", WATER), ("money and custom", "What else would the money do?", MONEY))
    for k, (name, q, color) in enumerate(layers):
        y = 0.6 + 1.6 * k
        c.polygon([(4.6, y), (13.1, y), (13.1, y + 1.5), (4.6, y + 1.5)], fill=tint(color, 0.82), color=color, width=1.1)
        words(c, 4.85, y + 1.03, rf"\textbf{{{name}}}", pos="right", color=color)
        words(c, 4.85, y + 0.48, q, pos="right")
        c.segment((3.3, 3.2), (4.5, y + 0.75), color=GREY, width=0.8)


@figure("e2-14-dread-and-unknown", size=(FULL, 3.3), kind="drawing",
        alt="A cross of two axes. To the right: more dread. Upwards: less known. In the four corners stand examples: a new substance in the water, a power plant with atoms, a bicycle, and a motorway.")
def dread(c):
    page(c, FULL, 3.3)
    x, y = 6.73, 4.1
    c.polygon([(x, y), (13.1, y), (13.1, 7.6), (x, 7.6)], fill=tint(STUFF, 0.85), color=None, layer=BACK)
    arrow(c, (0.4, y), (13.1, y), width=1.0)
    arrow(c, (x, 0.6), (x, 7.7), width=1.0)
    words(c, x, 8.05, "unknown, new, not to be seen")
    words(c, x, 0.25, "known for a long time")
    words(c, 13.1, y - 0.4, "more dread", pos="left")
    words(c, 0.4, y - 0.4, "less dread", pos="right")
    corner = ((3.3, 6.5, ("a new sweetener", "in a drink"), 0), (10.2, 6.8, ("a new substance", "in the water works;"), 1), (3.3, 2.1, ("a bicycle,", "a swim in the lake"), 0), (10.2, 2.1, ("a coal mine,", "an accident of a lorry"), 0))
    for a, b, t, k in corner:
        for i, s in enumerate(t):
            words(c, a, b - 0.48 * i, s)
        if k:
            words(c, a, b - 0.96, "a power plant with atoms")
    words(c, 10.2, 4.95, "here people ask for laws", color=STUFF)


@figure("e2-14-one-in-a-million", size=(FULL, 3.5), kind="particles",
        alt="A square that stands for a thousand by a thousand places. One row of it is dark, which is a thousand. Ten small points, each in a grey ring, are strewn in the square. One single point stands in the lower part, with an arrow to it.")
def million(c):
    page(c, FULL, 3.5)
    x0, y0, w = 0.3, 0.35, 8.1
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + w), (x0, y0 + w)], fill=tint(WATER, 0.82), color=GREY, width=0.8, layer=FILL)
    q = w / 1000
    c.polygon([(x0, y0 + 800 * q), (x0 + w, y0 + 800 * q), (x0 + w, y0 + 801 * q), (x0, y0 + 801 * q)], fill=INK, color=None)

    def square(i, j):
        c.polygon([(x0 + (i + a) * q, y0 + (j + b) * q) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))], fill=INK, color=None)

    rng = np.random.default_rng(11)
    ten = [(int(rng.uniform(60, 940)), int(rng.uniform(400, 740))) for _ in range(10)]
    for i, j in ten:
        square(i, j)
        c.circle((x0 + i * q, y0 + j * q), 0.13, color=GREY, width=0.5)
    c.circle((x0 + 500 * q, y0 + 150 * q), 0.22, color=STUFF, width=0.8)
    square(500, 150)
    words(c, 8.7, y0 + 800 * q + 0.25, r"\textbf{1 in 1000}", pos="right")
    words(c, 8.7, y0 + 800 * q - 0.22, "a whole row", pos="right")
    words(c, 8.7, 5.15, r"\textbf{1 in 100,000}", pos="right")
    words(c, 8.7, 4.68, "ten points, in grey rings", pos="right")
    words(c, 8.7, 1.8, r"\textbf{1 in a million}", pos="right")
    words(c, 8.7, 1.33, "one point, in the red ring", pos="right")
    c.segment((8.6, 1.6), (x0 + 500 * q + 0.25, y0 + 150 * q), color=GREY, width=0.7)


@figure("e2-14-check-news", size=(FULL, 3.1), kind="drawing",
        alt="Three cuttings from newspapers. Spray triples a rare illness: before, 1 case in a million people a year. Dust of the road: 4 percent more deaths of the heart: before, 250 a year in this town. Danger at the crossing doubled: before, 2 accidents a year.")
def check_news(c):
    page(c, FULL, 3.1)
    news = (("Spray triples a rare illness", "before: 1 case in a million people in a year", 0.012), ("Road dust: 4 percent more deaths of the heart", "before: 250 in this town in a year", -0.01), ("Danger at the crossing doubled", "before: 2 accidents in this town in a year", 0.008))
    assert round(0.1 * 2, 1) == 0.2 and 250 * 0.04 == 10
    for k, (head, base, a) in enumerate(news):
        y = 6.6 - 2.5 * k
        x0, x1 = 0.7 + 0.5 * (k % 2), 12.2 + 0.5 * (k % 2)
        d = a * (x1 - x0)
        c.polygon([(x0, y - 0.95), (x1, y - 0.95 + d), (x1, y + 0.95 + d), (x0, y + 0.95)], fill="#F5F1E6", color=GREY, width=0.9)
        words(c, (x0 + x1) / 2, y + 0.35, rf"\textbf{{{head}}}")
        words(c, (x0 + x1) / 2, y - 0.4, base, size=FINE)
