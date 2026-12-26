"""The drawings of E2, Chapter 14, sections 14.5 and 14.6, of the problems and of the summary: two ways to be wrong, the treaty as a
ledger, a letter with six lines, the table of the town meeting, the sheet of four sentences with two helps, an invented town, a thousand
wells, and the way from a number to a date."""

from _e2_14 import (
    AIR,
    BACK,
    COMPUTED,
    FILL,
    FULL,
    GREY,
    INK,
    LIFE,
    MONEY,
    SOIL,
    STUFF,
    WATER,
    Plot,
    arrow,
    card,
    figure,
    house,
    math,
    np,
    page,
    tint,
    words,
)

PAPER = "#FDFBF4"


@figure("e2-14-two-ways-to-be-wrong", size=(FULL, 3.0), kind="drawing",
        alt="A table of four fields. Columns: the danger is real, the danger is not there. Rows: we act, we wait. Act and real: right. Act and not there: money spent for nothing. Wait and real: people become ill. Wait and not there: right.")
def two_ways(c):
    page(c, FULL, 3.0)
    xs, ys, w, h = (2.3, 7.85), (3.55, 0.35), 5.35, 3.0
    words(c, xs[0] + w / 2, 7.05, r"\textbf{the danger is real}")
    words(c, xs[1] + w / 2, 7.05, r"\textbf{the danger is not there}")
    words(c, 1.15, ys[0] + h / 2, r"\textbf{we act}")
    words(c, 1.15, ys[1] + h / 2, r"\textbf{we wait}")
    cells = ((0, 0, LIFE, "right", "harm is avoided"), (1, 0, MONEY, "wrong", "money and work lost"), (0, 1, STUFF, "wrong", "people become ill"), (1, 1, LIFE, "right", "nothing is spent"))
    for i, j, color, head, text in cells:
        x, y = xs[i], ys[j]
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(color, 0.82), color=color, width=1.2)
        words(c, x + w / 2, y + 1.9, rf"\textbf{{{head}}}", color=color)
        words(c, x + w / 2, y + 1.15, text)


@figure("e2-14-ozone-treaty-as-a-decision", size=(FULL, 3.4), kind="story",
        alt="A page of a ledger with the date 16 September 1987. Three columns: measured, calculated, still argued about. Below stands a line for what the states did and a line for when they look again.")
def treaty(c):
    page(c, FULL, 3.4)
    c.polygon([(0.3, 0.25), (13.16, 0.25), (13.16, 8.4), (0.3, 8.4)], fill=PAPER, color=GREY, width=1.0)
    words(c, 6.73, 7.95, r"\textbf{Montreal, 16 September 1987}")
    cols = (("measured", INK, ("CFCs are found in", "the stratosphere.", "Over Antarctica half of", "the ozone is gone in", "spring.")),
            ("calculated", COMPUTED, ("Chlorine from CFCs", "can destroy ozone", "(since 1974).")),
            ("still argued about", STUFF, ("Why is there a hole?", "The flights that show it", "come in these weeks.")))
    for k, (head, color, text) in enumerate(cols):
        x = 0.6 + 4.2 * k
        words(c, x, 7.15, rf"\textbf{{{head}}}", pos="right", color=color)
        for i, s in enumerate(text):
            words(c, x, 6.45 - 0.5 * i, s, pos="right")
        if k:
            c.segment((x - 0.2, 3.95), (x - 0.2, 7.45), color=GREY, width=0.7)
    c.segment((0.5, 6.82), (12.96, 6.82), color=GREY, width=0.7)
    c.segment((0.5, 3.7), (12.96, 3.7), color=INK, width=1.2)
    words(c, 0.6, 3.05, r"\textbf{what they did}", pos="right", color=MONEY)
    words(c, 4.6, 3.05, "a first step: one half less by 1998", pos="right")
    words(c, 0.6, 1.95, r"\textbf{when they look again}", pos="right", color=MONEY)
    words(c, 4.6, 1.95, "they meet, with the new science on the table", pos="right")
    words(c, 4.6, 1.4, "(1990 in London: the law becomes stronger)", pos="right")


@figure("e2-14-decision-with-a-date", size=(FULL, 3.4), kind="drawing",
        alt="A letter to all houses in Lower Linden with six numbered lines: the number, what we do, what it costs, who pays, what we do not know, when we look again.")
def letter(c):
    page(c, FULL, 3.4)
    c.polygon([(0.5, 0.25), (12.96, 0.25), (12.96, 8.4), (0.5, 8.4)], fill=PAPER, color=GREY, width=1.0)
    words(c, 0.9, 7.85, r"\textbf{To all houses in Lower Linden}", pos="right")
    assert (600000 + 10 * 40000) / 10 / 800 == 125
    rows = (("the number", ("11 µg/L of arsenic. The limit is 10.",)),
            ("what we do", ("We build a filter. It runs in two years.", "Until then the well stays open. Other water: ask us.")),
            ("what it costs", ("600,000, and then 40,000 a year.",)),
            ("who pays", ("each household, about 125 a year for ten years",)),
            ("what we do not know", ("if the number will rise, and what one µg/L does",)),
            ("when we look again", ("We measure each month. In a year we decide anew.",)))
    y = 7.0
    for k, (head, text) in enumerate(rows):
        color = MONEY if k == 5 else INK
        c.circle((1.2, y), 0.24, color=color, fill="white", width=0.9)
        words(c, 1.2, y, str(k + 1), color=color)
        words(c, 1.65, y, rf"\textbf{{{head}}}", pos="right", color=color)
        for i, s in enumerate(text):
            words(c, 5.4, y - 0.5 * i, s, pos="right")
        y -= 1.0 + 0.55 * (len(text) - 1)


@figure("e2-14-lab-town-meeting", size=(FULL, 3.4), kind="drawing",
        alt="A table seen from above. Six cards lie around it: the head of the water works, a mother, the chemist, the mayor, a farmer, a doctor. In the middle lies a sheet with six empty lines, and beside it a card with 11 micrograms in a litre.")
def meeting(c):
    page(c, FULL, 3.4)
    c.rounded_rect(0.4, 0.3, 13.06, 8.35, 0.5, color=SOIL, fill=tint(SOIL, 0.85), width=1.5, layer=BACK)
    who = ("head of the water works", "a mother", "the chemist", "the mayor", "a farmer", "a doctor")
    for k, name in enumerate(who):
        x = (2.75, 6.73, 10.71)[k % 3]
        y = 7.1 if k < 3 else 1.55
        card(c, x - 1.85, y - 0.8, x + 1.85, y + 0.8)
        words(c, x, y + 0.35, str(k + 1), color=GREY)
        words(c, x, y - 0.25, name)
    c.polygon([(4.9, 2.75), (12.0, 2.75), (12.0, 5.95), (4.9, 5.95)], fill="white", color=INK, width=1.0)
    for i, s in enumerate(("number", "what we do", "what it costs", "who pays", "what we do not know", "when we look again")):
        y = 5.62 - 0.5 * i
        words(c, 5.1, y, s, pos="right")
        c.segment((8.6, y - 0.14), (11.8, y - 0.14), color=GREY, width=0.8)
    card(c, 1.3, 3.55, 3.9, 5.15)
    words(c, 2.6, 4.7, "arsenic")
    words(c, 2.6, 4.1, r"\textbf{11 µg/L}", color=STUFF)


@figure("e2-14-four-sentences", size=(FULL, 3.4), kind="drawing",
        alt="A sheet of five rows. In the first four stand the sentences about the ozone layer, about four molecules, about sulfur and methane, and about the rain. Beside each are four empty fields: number, comparison, ledger, better sentence. The fifth row is empty.")
def four(c):
    page(c, FULL, 3.4)
    c.polygon([(0.3, 0.25), (13.16, 0.25), (13.16, 8.4), (0.3, 8.4)], fill="white", color=GREY, width=1.0)
    cols = (6.85, 8.7, 10.5, 12.1)
    for x, s in zip(cols, ("number", "comparison", "ledger", "better"), strict=True):
        words(c, x, 7.95, rf"\textbf{{{s}}}")
    text = (("Sunlight and oxygen explain", "the ozone layer completely."), ("Four molecules in ten thousand", "cannot change anything."), ("We must cut sulfur and methane;", "both work equally fast."), ("The rain here has pH 5.6,", "so our air is dirty."), ("",))
    for k, t in enumerate(text):
        y = 6.95 - 1.45 * k
        words(c, 0.8, y, rf"\textbf{{{k + 1}}}", color=WATER if k < 4 else MONEY)
        for i, s in enumerate(t):
            words(c, 1.2, y + 0.24 - 0.48 * i, s, pos="right")
        if k == 4:
            c.segment((1.2, y - 0.3), (5.9, y - 0.3), color=MONEY, width=0.9)
        for x in cols:
            c.rounded_rect(x - 0.55, y - 0.42, x + 0.55, y + 0.42, 0.08, color=GREY, fill=tint(MONEY, 0.92) if k == 4 else None, width=0.9)
        c.segment((0.5, y + 0.72), (12.96, y + 0.72), color=GREY, width=0.5)


GIVEN = ((44, 0.43), (40, 1.3), (36, 3.3), (32, 6.4), (24, 8.8), (16, 5.2), (12, 2.0), (8, 0.13))


@figure("e2-14-milestone-chapman", size=(FULL, 3.3), kind="graph",
        alt="Height from 0 to 50 kilometres upwards against ozone in ten to the twelve molecules in a cubic centimetre. Eight crosses form a hill with two gaps, at 28 and 20 kilometres. A band at 26 kilometres shows where the hill of the measured layer is.")
def chapman(c):
    page(c, FULL, 3.3)
    q = Plot(c, (2.1, 1.2, 11.6, 7.6), (0, 12), (0, 50))
    q.axes(range(0, 13, 2), range(0, 51, 10), r"ozone, $10^{12}$ molecules in 1 cm³", "height, km")
    a, b = q.at(0, 25), q.at(12, 27)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(AIR, 0.65), color=None, layer=BACK)
    q.text(11.8, 30, "measured hill: 26 km", pos="left", color=AIR)
    for z, n in GIVEN:
        x, y = q.at(n, z)
        for s in (-1, 1):
            c.segment((x - 0.12, y - 0.12 * s), (x + 0.12, y + 0.12 * s), color=COMPUTED, width=1.6)
    for z in (28, 20):
        c.segment(q.at(0, z), q.at(12, z), color=MONEY, width=0.8, dash="dashed")
        q.text(0.3, z + 1.7 if z == 28 else z - 1.8, f"{z} km: ?", pos="right", color=MONEY)


@figure("e2-14-milestone-forcing", size=(FULL, 2.9), kind="graph",
        alt="The push in watts for each square metre against the carbon dioxide in the air from 200 to 800 ppm. The curve starts below zero, crosses zero at 278 and bends. An open ring stands on the curve at 425.6 ppm with a question mark.")
def forcing(c):
    page(c, FULL, 2.9)
    q = Plot(c, (1.9, 1.2, 12.4, 6.6), (200, 800), (-2, 6))
    q.axes(range(200, 801, 100), range(-2, 7, 2), "carbon dioxide in the air, ppm", "push, W/m²")
    xs = np.linspace(200, 800, 200)
    ys = 5.35 * np.log(xs / 278)
    assert abs(5.35 * math.log(425.6 / 278) - 2.28) < 0.005
    c.segment(q.at(200, 0), q.at(800, 0), color=GREY, width=0.8)
    q.points(xs, ys, COMPUTED, 1.8)
    c.point(q.at(278, 0), color=INK, r=3.5)
    q.text(290, -0.65, "278 ppm, about 1750", pos="right")
    c.point(q.at(425.6, 5.35 * math.log(425.6 / 278)), color=MONEY, r=4.5, hollow=True)
    q.text(410, 2.95, "425.6 ppm, 2025: ?", pos="left", color=MONEY)


@figure("e2-14-problem-town", size=(FULL, 3.4), kind="map",
        alt="A map of a town. On the left, up the slope, a kindergarten with its own well. In the middle the factory with a tank. On the right the houses and the town well. A road crosses from bottom to top between the kindergarten and the factory. A stream runs along the lower edge. Arrows show the ground water flowing from left to right.")
def town(c):
    page(c, FULL, 3.4)
    c.polygon([(0.2, 0.2), (13.26, 0.2), (13.26, 8.45), (0.2, 8.45)], fill=tint(LIFE, 0.88), color=GREY, width=0.8, layer=BACK)
    t = np.linspace(0, 1, 50)
    c.path([(0.2 + 13.06 * u, 1.15 + 0.22 * math.sin(9 * u)) for u in t], color=WATER, width=5.5, layer=FILL)
    words(c, 9.3, 0.55, "stream")
    c.segment((4.35, 0.25), (4.35, 8.4), color=GREY, width=8.0, layer=FILL)
    c.segment((4.35, 0.3), (4.35, 8.35), color="white", width=0.9, dash="dashed")
    words(c, 4.65, 7.9, "road", pos="right")
    house(c, 1.0, 5.2, 1.2, 1.0)
    words(c, 1.75, 7.2, "kindergarten")
    for x, y in ((2.85, 5.45), (10.6, 4.55)):
        c.circle((x, y), 0.2, color=WATER, fill="white", width=2.0)
    words(c, 2.85, 4.9, "own well")
    c.polygon([(6.0, 5.4), (8.0, 5.4), (8.0, 6.3), (7.35, 6.8), (7.35, 6.3), (6.7, 6.8), (6.7, 6.3), (6.0, 6.8)], fill=tint(GREY, 0.6), color=INK, width=1.0)
    words(c, 6.9, 7.2, "factory")
    c.rounded_rect(8.25, 5.4, 8.75, 6.35, 0.12, color=STUFF, fill=tint(STUFF, 0.5), width=1.2)
    words(c, 8.5, 6.75, "tank")
    for x, y in ((10.6, 5.4), (11.6, 5.55), (12.4, 5.2), (10.9, 6.6), (11.9, 6.65)):
        house(c, x, y, 0.65, 0.55)
    words(c, 10.9, 4.55, "town well", pos="right")
    for x in (1.2, 5.6, 9.4):
        for y in (2.4, 3.3):
            arrow(c, (x, y), (x + 1.9, y), color=WATER, width=1.1)
    words(c, 6.6, 3.95, "ground water flows this way", color=WATER)
    words(c, 0.45, 8.05, "up the slope", pos="right", color=GREY)
    words(c, 13.0, 8.05, "down the slope", pos="left", color=GREY)


@figure("e2-14-problem-false-alarm", size=(FULL, 2.8), kind="drawing",
        alt="A field of a thousand small squares, fifty in a row and twenty rows. Ten squares are red and strewn over the field. All others are light.")
def alarm(c):
    page(c, FULL, 2.8)
    s, x0, y0 = 0.25, 0.48, 1.35
    rng = np.random.default_rng(3)
    bad = {int(v) for v in rng.choice(1000, 10, replace=False)}
    assert len(bad) == 10
    for k in range(1000):
        x, y = x0 + s * (k % 50), y0 + s * (k // 50)
        c.polygon([(x, y), (x + 0.19, y), (x + 0.19, y + 0.19), (x, y + 0.19)], fill=STUFF if k in bad else tint(WATER, 0.7), color=None)
    words(c, 6.73, 0.7, "10 wells have too much, 990 do not")


@figure("e2-14-summary-decision", size=(FULL, 2.9), kind="drawing",
        alt="Five boxes in a row: number, dose, risk, choice, date. Under the first three stands: science, with a doubt. An arrow leads from the date back to the number.")
def summary(c):
    page(c, FULL, 2.9)
    boxes = (("number", "µg/L", WATER), ("dose", "µg for each kg", COMPUTED), ("risk", "how many ill?", STUFF), ("choice", "what, who pays", MONEY), ("date", "look again", MONEY))
    for k, (head, text, color) in enumerate(boxes):
        x = 1.45 + 2.64 * k
        c.rounded_rect(x - 1.15, 2.9, x + 1.15, 4.7, 0.15, color=color, fill=tint(color, 0.85), width=1.3)
        words(c, x, 4.15, rf"\textbf{{{head}}}", color=color)
        words(c, x, 3.45, text)
        if k < 4:
            arrow(c, (x + 1.2, 3.8), (x + 1.46, 3.8))
    c.segment((0.3, 2.35), (7.88, 2.35), color=GREY, width=1.0)
    words(c, 4.09, 1.85, "science, each step with its doubt")
    c.segment((8.22, 2.35), (13.16, 2.35), color=MONEY, width=1.0)
    words(c, 10.69, 1.85, "a decision, signed by somebody")
    c.path([(12.01, 4.75), (12.01, 5.9), (1.45, 5.9)], color=GREY, width=1.3)
    arrow(c, (1.45, 5.9), (1.45, 4.78), color=GREY, width=1.3)
    words(c, 6.73, 6.3, "a new number, or new knowledge")
