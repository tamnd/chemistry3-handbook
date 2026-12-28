"""E3, Chapter 13, the opening and Section 1: the label, the three views, the list, the hundreds and the square."""

from _e3_13 import (
    ACID,
    COLD,
    COMPUTED,
    FULL,
    GREY,
    HEAT,
    INK,
    LEAF,
    LIVE,
    ORANGE,
    RED,
    SMALL,
    SUGAR,
    WRONG,
    YELLOW,
    figure,
    heap,
    hip,
    hook,
    label,
    lemon,
    lines,
    page,
    panel,
    rows,
    sack,
    sk,
    tint,
    tomato,
    way,
    words,
)


@figure("e3-13-opening-one-label", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left, the back of an invented packet of soup with three lines in colour: antioxidant E300, colour E160d, acid E330. Three "
            "arrows go to the right, to a rose hip with the words vitamin C, to a tomato with the words lycopene, the red, and to a "
            "lemon with the words citric acid.")
def opening(c):
    page(c, FULL, 2.7)
    y = label(c, 0.3, 0.4, 5.6, 6.45, "Soup from a packet")
    rows(c, 0.6, y, ["Starch, dried vegetables,", "sugar, salt,"])
    places = (5.55, 3.4, 1.25)
    for k, (job, number, color, name, more) in enumerate((("antioxidant", "E300", ORANGE, "vitamin C", "in a rose hip"), ("colour", "E160d", RED, "lycopene, the red", "of a tomato"), ("acid", "E330", YELLOW, "citric acid", "in a lemon"))):
        v = 3.9 - 1.05 * k
        words(c, 0.6, v, job, pos="right")
        c.rounded_rect(3.35, v - 0.33, 5.0, v + 0.33, 0.12, fill=tint(color, 0.8), color=color, width=1.2)
        words(c, 4.17, v, rf"\textbf{{{number}}}")
        way(c, (5.1, v), (7.4, places[k]), color=color, width=1.8)
        (hip, tomato, lemon)[k](c, 8.4, places[k] - (0.05 if k == 0 else 0), (0.55, 0.72, 0.65)[k])
        words(c, 9.7, places[k] + 0.24, rf"\textbf{{{name}}}", pos="right")
        words(c, 9.7, places[k] - 0.24, more, pos="right")


@figure("e3-13-three-views-citric-acid", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three panels. Left, a lemon and a heap of white powder beside a bag. In the middle, one skeletal formula of citric acid with "
            "three acid groups and one OH group. Right, the formula C6H8O7, the number E330 and the job, acid.")
def three_views(c):
    page(c, FULL, 2.75)
    spans = ((0.15, 4.1), (4.4, 9.2), (9.5, 13.3))
    for (a, b), name, under in zip(spans, ("what you see", "what it is made of", "how we write it"), ("two sources", "one molecule for both", "three ways to name it"), strict=True):
        panel(c, a, 0.2, b, 6.2)
        words(c, (a + b) / 2, 6.55, name)
        words(c, (a + b) / 2, 0.7, under)
    lemon(c, 1.3, 4.9, 0.62)
    lines(c, 2.95, 4.9, ["from", "a fruit"])
    heap(c, 1.3, 2.2, 1.7, 0.6)
    lines(c, 3.05, 2.45, ["from", "a tank"])
    sk(c, "citric-acid", 6.8, 3.55, bond=0.72)
    c.text((11.4, 5.0), r"$\mathrm{C_6H_8O_7}$", pos="center", gap=0)
    c.rounded_rect(10.5, 3.15, 12.3, 3.95, 0.12, fill=tint(YELLOW, 0.8), color=YELLOW, width=1.2)
    words(c, 11.4, 3.55, r"\textbf{E330}")
    words(c, 11.4, 2.1, "job: acid")


@figure("e3-13-who-writes-the-list", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Four boxes in a row with arrows from left to right: a factory asks and brings studies; a committee of scientists judges "
            "them; governments and the parliament write the law; the label repeats job and number. A dashed arrow goes back from the "
            "law to the committee with the words old numbers are looked at again.")
def who_writes(c):
    page(c, FULL, 2.6)
    boxes = ((0.2, 3.0, "Factory", ["asks for a use", "and brings", "the studies"], GREY), (3.7, 6.5, "Committee", ["scientists", "judge", "the studies"], COMPUTED),
             (7.2, 10.0, "Law", ["governments and", "the parliament", "decide"], ACID), (10.7, 13.3, "Label", ["job and name,", "or job and", "number"], SUGAR))
    for a, b, name, more, color in boxes:
        panel(c, a, 2.5, b, 6.0, color, 0.88, 1.2)
        words(c, (a + b) / 2, 5.5, rf"\textbf{{{name}}}", color=color)
        for k, t in enumerate(more):
            words(c, (a + b) / 2, 4.6 - 0.55 * k, t)
    for a, b in ((3.05, 3.65), (6.55, 7.15), (10.05, 10.65)):
        way(c, (a, 4.2), (b, 4.2), width=2.0)
    c.path([(8.6, 2.4), (8.6, 1.4), (5.1, 1.4), (5.1, 2.4)], color=HEAT, width=1.6, dash="dashed", arrow="->")
    words(c, 6.85, 0.85, "old numbers are looked at again", color=HEAT)


@figure("e3-13-classes-of-numbers", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A table in seven rows. E100 to E199, colours, E140 the green of leaves. E200, preservatives, E202 potassium sorbate. E300, "
            "antioxidants and acids, E300 vitamin C. E400, thicken and bind, E440 pectin. E500, steer the pH or keep a powder loose, "
            "E500 baking soda. E600, make a taste stronger, E621 sodium glutamate. E900, waxes, gases, sweeteners, E948 oxygen.")
def classes(c):
    page(c, FULL, 3.1)
    table = (("E100 to E199", "colours", "E140, the green of leaves", LEAF), ("E200 to E299", "preservatives", "E202, a salt of sorbic acid", COLD),
             ("E300 to E399", "antioxidants and acids", "E300, vitamin C", ORANGE), ("E400 to E499", "thicken and bind", "E440, pectin of apples", SUGAR),
             ("E500 to E599", "steer the pH, keep loose", "E500, baking soda", GREY), ("E600 to E699", "make a taste stronger", "E621, sodium glutamate", ACID),
             ("E900 to E999", "waxes, gases, sweeteners", "E948, oxygen", COMPUTED))
    for x, t in ((0.4, "Number"), (3.4, "Usual job"), (8.4, "One example")):
        words(c, x, 7.45, rf"\textbf{{{t}}}", pos="right")
    for k, (number, job, one, color) in enumerate(table):
        y = 6.65 - 1.0 * k
        c.rounded_rect(0.2, y - 0.4, 2.95, y + 0.4, 0.12, fill=tint(color, 0.85), color=color, width=1.1)
        words(c, 1.57, y, number)
        words(c, 3.4, y, job, pos="right")
        words(c, 8.4, y, one, pos="right")
        if k:
            c.segment((3.4, y + 0.5), (13.2, y + 0.5), color=GREY, width=0.4)


@figure("e3-13-number-and-origin", size=(FULL, 3.2), aspect="auto", kind="map",
        alt="A square with two axes. To the right, from nature to made in works. Upwards, more harm is known from small amounts. Down "
            "left vitamin C, up left aflatoxin from a mould, down right sucralose, up right acrylamide, which reaches over to the "
            "side of nature because it also forms in a pan. Citric acid is a long field at the bottom over both sides.")
def square(c):
    page(c, FULL, 3.2)
    x0, y0, x1, y1 = 2.6, 1.3, 13.0, 7.75
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    for a, b, d, e, color in ((x0, y0, xm, ym, LIVE), (xm, y0, x1, ym, LIVE), (x0, ym, xm, y1, HEAT), (xm, ym, x1, y1, HEAT)):
        c.polygon([(a, b), (d, b), (d, e), (a, e)], fill=tint(color, 0.93), color="white", width=2.0)
    way(c, (x0, y0), (x1 + 0.2, y0))
    way(c, (x0, y0), (x0, y1 + 0.2))
    words(c, (x0 + xm) / 2, 0.85, "nature makes it")
    words(c, (x1 + xm) / 2, 0.85, "works make it")
    lines(c, 1.3, (ym + y1) / 2, ["harm known", "from small", "amounts"])
    lines(c, 1.3, (ym + y0) / 2, ["no harm", "known from", "small amounts"])

    def field(x, y, w, h, name, more, color):
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.3, fill="white", color=color, width=1.6)
        words(c, x, y + 0.24, rf"\textbf{{{name}}}", color=color)
        words(c, x, y - 0.24, more, size=SMALL)
    field(4.7, 6.7, 3.6, 1.1, "aflatoxin", "from a mould", HEAT)
    field(8.6, 5.35, 6.2, 1.1, "acrylamide", "from works, and from a hot pan", HEAT)
    field(5.0, 3.75, 4.3, 1.1, "vitamin C", "from fruit, and from works", LIVE)
    field(10.9, 3.75, 3.4, 1.1, "sucralose", "only from works", LIVE)
    field(7.8, 2.1, 8.6, 1.1, "citric acid", "from a lemon, and from a mould in a tank", LIVE)


@figure("e3-13-check-same-molecule", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Two boxes with the same skeletal formula of vitamin C, a ring of five with four OH groups and a double bond in the ring. "
            "Under the left one stands from a rose hip and under the right one from works. The drawings do not differ.")
def same(c):
    page(c, FULL, 2.4)
    for x, name in ((3.45, "from a rose hip"), (10.0, "from works")):
        panel(c, x - 3.1, 0.9, x + 3.1, 5.85)
        sk(c, "ascorbic-acid", x, 3.4, bond=0.85)
        words(c, x, 0.4, name)


@figure("e3-13-error-numbers-are-poison", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Two panels. Left, crossed out: a label with E300 has a warning sign, and a sack of maize without a number has a tick. "
            "Right: the label with E300 has the words antioxidant, a job, and the same sack holds one dark grain with the words "
            "no number, not on a label.")
def error(c):
    page(c, FULL, 2.9)
    for a, b, name, color in ((0.2, 6.5, "Not so", WRONG), (6.95, 13.25, "Better", LIVE)):
        panel(c, a, 0.2, b, 6.6, color, 0.95, 1.2)
        words(c, (a + b) / 2, 6.95, rf"\textbf{{{name}}}", color=color)
        m = a + 1.75
        c.rounded_rect(m - 1.0, 3.0, m + 1.0, 5.0, 0.1, fill="white", color=INK, width=1.2)
        words(c, m, 4.35, r"\textbf{E300}")
        for k in range(2):
            c.segment((m - 0.7, 3.75 - 0.32 * k), (m + 0.7, 3.75 - 0.32 * k), color=GREY, width=1.4)
        sack(c, a + 4.7, 2.9, 1.8, 2.2, name="maize")
    x = 1.95
    c.polygon([(x - 0.45, 5.3), (x + 0.45, 5.3), (x, 6.1)], fill="#FDE047", color=INK, width=1.3)
    words(c, x, 5.56, r"\textbf{!}")
    hook(c, 4.9, 5.7, 0.35, LIVE, 2.6)
    lines(c, 1.95, 1.7, ["a number,", "so poison"])
    lines(c, 4.9, 1.7, ["no number,", "so clean"])
    c.segment((0.45, 2.55), (6.25, 6.35), color=WRONG, width=2.4)
    c.segment((0.45, 6.35), (6.25, 2.55), color=WRONG, width=2.4)
    lines(c, 8.7, 1.7, ["the number", "tells the job:", "antioxidant"])
    for dx, dy in ((-0.45, 3.3), (0.1, 3.35), (0.5, 3.25), (-0.2, 4.35), (0.35, 4.3)):
        c.circle((11.65 + dx, dy), 0.11, fill="#FDE047", color=YELLOW, width=0.9)
    c.circle((11.65 - 0.55, 4.3), 0.13, fill=INK, color=INK, width=0.9)
    way(c, (10.4, 5.75), (11.0, 4.45), color=HEAT, width=1.4)
    words(c, 10.3, 6.0, "one bad grain", color=HEAT)
    lines(c, 11.65, 1.7, ["what is unwanted", "has no number"])


