"""E4, Chapter 1: the figures of the balance of the core, of the other cores, of the wrong idea and of the summary."""

from _e4_01 import (
    AIR,
    BACK,
    CORE,
    CRUST,
    EARTH,
    FILL,
    GREY,
    INNER,
    IRON,
    LINE,
    MARK,
    MELT,
    PALE,
    RIGHT,
    ROCK,
    SHARE,
    SULFUR,
    WRONG,
    arrow,
    card,
    curve,
    dot,
    iron_of_core,
    lead,
    left,
    mark,
    math,
    page,
    planet,
    plot,
    rect,
    says,
    tint,
    words,
)
from chb.figlib import FULL, figure

Q = CORE / EARTH


def bag(c, x, y, w, h, colour="#B08D57"):
    """A closed bag, tied at the top."""
    c.polygon([(x - 0.42 * w, y), (x - 0.5 * w, y + 0.35 * h), (x - 0.4 * w, y + 0.62 * h), (x - 0.12 * w, y + 0.8 * h), (x - 0.24 * w, y + h), (x, y + 0.93 * h),
               (x + 0.24 * w, y + h), (x + 0.12 * w, y + 0.8 * h), (x + 0.4 * w, y + 0.62 * h), (x + 0.5 * w, y + 0.35 * h), (x + 0.42 * w, y)],
              fill=tint(colour, 0.55), color=colour, width=1.4, layer=FILL)
    c.segment((x - 0.15 * w, y + 0.8 * h), (x + 0.15 * w, y + 0.8 * h), color="#7A3E1B", width=2.4)


@figure("e4-01-the-balance-with-one-unknown", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Two rows with three parts each, joined by a minus and an equals sign. Above: a bill of 3 kilograms of fruit, minus apples and pears of 2 kilograms on a table, is a closed bag with 1 kilogram. Below: 326.8 kilograms of iron in 1000 kilograms of Earth, minus 42.5 kilograms in mantle and crust, is 284.3 kilograms in the core.")
def one_unknown(c):
    """E4, Chapter 1, fig:wtc-one-unknown."""
    page(c, FULL, 3.1)
    for x, t in ((2.2, "the whole"), (6.85, "what you can see"), (11.5, "the rest")):
        words(c, x, 7.5, t, colour="mutedtext")
    for x, t in ((4.5, "$-$"), (9.2, "$=$")):
        for y in (5.7, 2.1):
            words(c, x, y, t, size="large")
    c.polygon([(1.0, 4.6), (1.0, 6.95), (3.4, 6.95), (3.4, 4.6), (3.1, 4.75), (2.8, 4.6), (2.5, 4.75), (2.2, 4.6), (1.9, 4.75), (1.6, 4.6), (1.3, 4.75)],
              fill="#FBFAF6", color=GREY, width=1.1, layer=BACK)
    words(c, 2.2, 6.5, "bill")
    c.segment((1.3, 6.2), (3.1, 6.2), color=PALE, width=1.0)
    words(c, 2.2, 5.75, "fruit")
    words(c, 2.2, 5.25, "3.0 kg")
    c.segment((5.1, 5.25), (8.6, 5.25), color="#7A5C3E", width=3.0)
    for u in (5.4, 8.3):
        c.segment((u, 5.25), (u, 4.55), color="#7A5C3E", width=2.2)
    for i in range(4):
        c.circle((5.45 + 0.42 * i, 5.5), 0.21, fill="#D9593B", color="#9A2E17", width=0.8, layer=FILL)
    for i in range(3):
        u = 7.35 + 0.42 * i
        c.polygon([(u - 0.19, 5.44), (u - 0.1, 5.3), (u + 0.1, 5.3), (u + 0.19, 5.44), (u + 0.12, 5.66), (u + 0.05, 5.86), (u - 0.05, 5.86), (u - 0.12, 5.66)],
                  fill="#C9CF5A", color="#7C8421", width=0.8, layer=FILL)
    words(c, 6.1, 6.15, "1.2 kg")
    words(c, 7.8, 6.25, "0.8 kg")
    bag(c, 11.5, 4.65, 1.7, 2.1)
    words(c, 11.5, 5.35, "1.0 kg")
    c.segment((0.1, 4.1), (13.35, 4.1), color=PALE, width=1.0)
    planet(c, 2.2, 2.35, 1.1, Q)
    words(c, 2.2, 0.85, "326.8 kg of iron")
    words(c, 2.2, 0.4, "in 1000 kg of Earth", colour="mutedtext")
    c.circle((6.85, 2.35), 1.1, fill=tint(ROCK, 0.72), color=ROCK, width=1.4, layer=BACK)
    c.circle((6.85, 2.35), 1.1 * Q, fill="#ffffff", color=GREY, width=0.9, layer=FILL, dash="dashed")
    words(c, 6.85, 0.85, "42.5 kg of iron")
    words(c, 6.85, 0.4, "in mantle and crust", colour="mutedtext")
    c.circle((11.5, 2.35), 1.1 * Q, fill=tint(IRON, 0.45), color=IRON, width=1.4, layer=BACK)
    assert abs(326.8 - 675 * 0.063 - 284.3) < 0.05
    words(c, 11.5, 0.85, "284.3 kg of iron")
    words(c, 11.5, 0.4, "in the core", colour="mutedtext")


@figure("e4-01-where-the-iron-lies", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A field of one hundred squares, one for each kilogram of iron. 87 squares are violet for the core and 13 are green for mantle and crust. A note says that the crust would fill less than a fifth of one square.")
def where(c):
    """E4, Chapter 1, fig:wtc-where."""
    page(c, FULL, 2.6)
    core = 100 * SHARE * iron_of_core(SHARE) / 32.68
    assert round(core) == 87
    d = 0.42
    for n in range(100):
        i, j = n // 5, n % 5
        colour = IRON if n < 87 else ROCK
        x, y = 0.6 + i * (d + 0.2), 3.0 + j * (d + 0.12)
        rect(c, x, y, x + d, y + d, colour=colour, width=0.8, fill=tint(colour, 0.4), layer=FILL)
    words(c, 5.9, 6.15, "core: 87 kg", colour=IRON)
    words(c, 11.9, 6.15, "the rocks: 13 kg", colour=ROCK)
    assert 0.01 * 5.63 / 32.68 * 100 < 0.2
    left(c, 6.6, 2.05, "The crust has less than a fifth of one square.")
    lead(c, (12.35, 2.3), (12.55, 2.97))
    left(c, 0.6, 0.95, "one square is 1 kg of 100 kg of iron", colour="mutedtext")
    says(c, 13.35, 0.35, "computed")


@figure("e4-01-core-from-the-rest", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A falling curve: the iron of the core in percent against the share of the mass in the core. It crosses the dashed line of 100 percent at 28.2 percent. The point of the Earth lies at 32.5 and 87.5. At a share of 50 percent the core would have 59 percent iron.")
def from_the_rest(c):
    """E4, Chapter 1, fig:wtc-core-from-the-rest."""
    page(c, FULL, 2.9)
    at = plot(c, (1.6, 1.35, 9.6, 6.3), (20, 50), (40, 140), (20, 25, 30, 35, 40, 45, 50), (40, 60, 80, 100, 120, 140), "share of the mass in the core, in percent",
              "iron in the core, in percent", grid=True)
    limit = (32.68 - 6.30) / (100 - 6.30) * 100
    assert abs(limit - 28.15) < 0.01 and abs(iron_of_core(0.5) - 59.06) < 0.01
    rect(c, *at(20, 100), *at(50, 140), colour=None, width=0, fill=tint(WRONG, 0.9), layer=BACK)
    c.segment(at(20, 100), at(50, 100), color=WRONG, width=1.3, dash="dashed")
    curve(c, at, lambda x: iron_of_core(x / 100), 20, 50, colour=IRON, width=2.0)
    mark(c, *at(limit, 100), colour=WRONG)
    words(c, at(limit, 0)[0] + 0.1, at(0, 107)[1], "28.2", pos="right", colour=WRONG)
    dot(c, *at(32.5, iron_of_core(SHARE)), colour="ink", r=0.11)
    left(c, at(33.4, 0)[0], at(0, 90)[1], "the Earth, 87.5")
    words(c, *at(41, 122), "impossible: more than 100", colour=WRONG)
    left(c, 10.1, 5.6, ["whole Earth:", r"32.68 \% iron"])
    left(c, 10.1, 4.3, ["mantle:", r"6.30 \% iron"], colour=ROCK)
    left(c, 10.1, 3.0, ["the core takes", "the rest"], colour=IRON)
    says(c, 13.35, 0.3, "computed")


@figure("e4-01-what-is-the-light-part", size=(FULL, 3.15), aspect="auto", kind="drawing",
        alt="A table of five candidates with bars for the shares found in the literature, in percent of the outer core: oxygen 0.8 to 5.3, silicon 0 to 4.0, sulfur 1.7, carbon 0.2, hydrogen 0 to 0.26. Behind each stands the word open.")
def light_part(c):
    """E4, Chapter 1, fig:wtc-light-part."""
    page(c, FULL, 3.15)
    x0, unit = 3.5, 1.2
    for v in range(7):
        c.segment((x0 + v * unit, 1.35), (x0 + v * unit, 6.75), color="light", width=0.7, layer=BACK)
        words(c, x0 + v * unit, 1.0, str(v))
    words(c, x0 + 3 * unit, 0.5, "percent of the outer core, by mass", colour="mutedtext")
    for i, (name, a, b, t, colour) in enumerate((("oxygen", 0.8, 5.3, "0.8 to 5.3", AIR), ("silicon", 0, 4.0, "0 to 4.0", ROCK), ("sulfur", 1.7, 1.7, "1.7", SULFUR),
                                                 ("carbon", 0.2, 0.2, "0.2", LINE), ("hydrogen", 0, 0.26, "0 to 0.26", GREY))):
        y = 6.2 - i * 1.0
        left(c, 0.2, y, name)
        if b > a:
            rect(c, x0 + a * unit, y - 0.2, x0 + b * unit, y + 0.2, colour=colour, width=1.0, fill=tint(colour, 0.45), layer=FILL)
        else:
            dot(c, x0 + a * unit, y, colour, 0.13)
        left(c, x0 + b * unit + 0.22, y, t)
        words(c, 12.4, y, "open", colour=MELT)
    words(c, 12.4, 7.2, "verdict", colour="mutedtext")
    left(c, 0.2, 7.2, "guest of the iron", colour="mutedtext")
    c.segment((x0, 1.35), (x0, 6.75), width=1.0)


@figure("e4-01-check-balance-a-loaf", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Three parts with a minus and an equals sign. A whole loaf of 900 grams with 18 grams of salt, minus a crust of 200 grams with 5 grams of salt, is a crumb of 700 grams with an unknown amount of salt.")
def loaf(c):
    """E4, Chapter 1, fig:wtc-check-loaf."""
    page(c, FULL, 2.0)
    brown, pale = "#A5682A", "#F1DFC0"

    def shape(x, y, w, h):
        return [(x - w / 2, y), (x - w / 2, y + 0.45 * h), (x - 0.46 * w, y + 0.75 * h), (x - 0.3 * w, y + 0.97 * h), (x, y + h * 1.05), (x + 0.3 * w, y + 0.97 * h),
                (x + 0.46 * w, y + 0.75 * h), (x + w / 2, y + 0.45 * h), (x + w / 2, y)]

    for x, kind, g, salt, name in ((2.3, "whole", 900, "18 g of salt", "the whole loaf"), (6.85, "crust", 200, "5 g of salt", "the crust"), (11.4, "crumb", 700, "salt: ?", "the crumb")):
        if kind != "crumb":
            c.polygon(shape(x, 2.1, 3.0, 1.9), fill=brown, color="#6E4015", width=1.2, layer=BACK)
        c.polygon(shape(x, 2.25, 2.66, 1.6), fill="#ffffff" if kind == "crust" else pale, color=brown, width=0.8, layer=FILL)
        words(c, x, 3.0, f"{g} g")
        words(c, x, 1.55, name, colour="mutedtext")
        words(c, x, 1.05, salt, colour=MELT if kind == "crumb" else "ink")
    words(c, 4.55, 3.0, "$-$", size="large")
    words(c, 9.15, 3.0, "$=$", size="large")
    says(c, 13.35, 0.3, "invented")


@figure("e4-01-five-cores", size=(FULL, 3.35), aspect="auto", kind="drawing",
        alt="Six cut bodies, all drawn to the same size. The core takes 83 percent of the radius of Mercury, about half of Venus with a dashed border, 55 percent of the Earth, 49 percent of Mars and 19 percent of the Moon. The core of Vesta has a dashed border and a question mark. Shares of the mass: 67, 27, 32.5, 20.4, 1.2 and about 15 percent.")
def cores(c):
    """E4, Chapter 1, fig:wtc-five-cores."""
    page(c, FULL, 3.35)
    bodies = (("Mercury", 2020 / 2440, r"67 \%", 0), ("Venus", 0.5, r"27 \%", 1), ("the Earth", Q, r"32.5 \%", 0), ("Mars", 1662 / 3390, r"20.4 \%", 0),
              ("the Moon", 330 / 1737, r"1.2 \%", 0), ("Vesta", 0.33, r"about 15 \%", 2))
    for n, (name, q, share, unsure) in enumerate(bodies):
        x, y = 2.35 + 4.5 * (n % 3), 6.75 - 4.15 * (n // 3)
        planet(c, x, y, 1.45, q, dash="dashed" if unsure else "solid", metal=0.45 if not unsure else 0.7)
        if unsure == 2:
            words(c, x, y, "?", size="large")
        words(c, x, y - 1.75, name)
        words(c, x, y - 2.18, share, colour=IRON)


@figure("e4-01-how-we-know", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A table with six rows in three colours. Measured: mean density 5513, from pull and radius; border at 2890 kilometres, from waves; turning number 0.3307, from the slow swing of the axis. Computed: core has 32.5 percent of the mass; core has 80 to 90 percent iron, with the recipe of the stones. Open: which light element.")
def how_we_know(c):
    """E4, Chapter 1, fig:wtc-how-we-know."""
    page(c, FULL, 3.4)
    rows = (("mean density 5513 kg/m³", "pull and radius", "measured", RIGHT), ("a border at 2890 km", "waves of earthquakes", "measured", RIGHT),
            ("turning number 0.3307", "swing of the axis", "measured", RIGHT), (r"32.5 \% of the mass is core", "waves, in thin shells", "computed", AIR),
            (r"80 to 90 \% of the core is iron", "stones and a balance", "computed", AIR), ("the light part of the core", "nobody knows yet", "open", MELT))
    for x, t in ((0.3, "what we say"), (6.0, "where it comes from"), (11.3, "so it is")):
        left(c, x, 8.15, t, colour="mutedtext")
    for i, (what, where_from, kind, colour) in enumerate(rows):
        y = 7.2 - 1.25 * i
        c.rounded_rect(0.1, y - 0.5, 13.35, y + 0.5, 0.15, color=colour, width=0.9, fill=tint(colour, 0.9), layer=BACK)
        left(c, 0.3, y, what)
        left(c, 6.0, y, where_from)
        left(c, 11.3, y, kind, colour=colour)


@figure("e4-01-error-nobody-was-there", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left, a doctor holds a listening tube to the chest of a patient, with thin arcs for the sound. Right, a cut Earth with an earthquake at one side and an instrument at the other side; blue waves go through the core to the instrument.")
def error_nobody(c):
    """E4, Chapter 1, fig:wtc-error-nobody."""
    page(c, FULL, 2.6)
    card(c, 0.1, 0.85, 6.5, 6.4, colour=PALE)
    card(c, 6.95, 0.85, 13.35, 6.4, colour=PALE)
    skin, coat, shirt = "#E8C9A8", "#FFFFFF", tint(AIR, 0.6)
    for x, body, side in ((4.35, shirt, -1), (1.85, coat, 1)):
        c.polygon([(x - 0.75, 1.1), (x - 0.75, 3.1), (x - 0.5, 3.6), (x + 0.5, 3.6), (x + 0.75, 3.1), (x + 0.75, 1.1)], fill=body, color=GREY, width=1.1, layer=BACK)
        c.circle((x, 4.3), 0.6, fill=skin, color=GREY, width=1.1, layer=BACK)
        c.path([(x - 0.6, 4.4), (x - 0.45, 4.8), (x, 4.98), (x + 0.45, 4.8), (x + 0.6, 4.4)], color="#4A3426" if side > 0 else "#7A7A80", width=4.0)
        c.circle((x + side * 0.28, 4.35), 0.045, fill=LINE, color=LINE, width=0.4, layer=MARK)
        c.path([(x + side * 0.15, 4.0), (x + side * 0.38, 3.98)], color="#8A4B3A", width=1.2)
    c.path([(2.25, 3.25), (2.8, 3.0), (3.6, 2.95)], color=skin, width=7.0)
    c.path([(1.75, 4.2), (1.72, 3.7), (2.1, 3.3), (2.75, 3.2), (3.72, 2.95)], color=LINE, width=1.6, smooth=True)
    c.circle((3.78, 2.95), 0.16, fill=GREY, color=LINE, width=0.8, layer=MARK)
    for r in (0.35, 0.6, 0.85):
        c.arc((3.78, 2.95), r, -38, 38, color=MELT, width=1.4)
    words(c, 3.3, 5.75, "the doctor listens")
    words(c, 3.3, 0.35, "nobody opens the patient", colour="mutedtext")
    x, y, r = 10.15, 3.2, 1.95
    planet(c, x, y, r, Q, INNER / EARTH, stone=0.82, metal=0.65)
    star = [(x - r + (0.24 if i % 2 == 0 else 0.1) * math.sin(i * math.pi / 5), y + (0.24 if i % 2 == 0 else 0.1) * math.cos(i * math.pi / 5)) for i in range(10)]
    c.polygon(star, fill=MELT, color=MELT, width=0.6, layer=MARK)
    for d in (0.62, 0.25, -0.25, -0.62):
        c.path([(x - r, y), (x - 0.95, y + d), (x + 0.95, y + d), (x + r, y)], color=AIR, width=1.4, smooth=True)
    rect(c, x + r, y - 0.2, x + r + 0.42, y + 0.2, colour=LINE, fill="#ffffff", width=1.2, layer=MARK)
    c.path([(x + r + 0.05, y), (x + r + 0.13, y), (x + r + 0.18, y + 0.13), (x + r + 0.25, y - 0.13), (x + r + 0.3, y), (x + r + 0.38, y)], color=WRONG, width=1.0, layer=MARK)
    words(c, x, 5.75, "the instrument listens")
    words(c, x, 0.35, "nobody opens the Earth", colour="mutedtext")


@figure("e4-01-problem-two-planets", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two cut planets of the same size with a radius of 5000 kilometres. The left one has a core of 2000 kilometres, the right one a core of 3000 kilometres. Both have the mass 3.0 times ten to the 24 kilograms and the turning number 0.36.")
def two_planets(c):
    """E4, Chapter 1, fig:wtc-problem-two-planets."""
    page(c, FULL, 2.4)
    for x, a in ((3.1, 2000), (10.35, 3000)):
        planet(c, x, 3.75, 2.1, a / 5000)
        c.path([(x, 3.75), (x + 2.1 * a / 5000, 3.75)], color="ink", width=1.2, arrow="->", layer=MARK)
        words(c, x, 3.38 if a == 2000 else 3.4, f"{a} km")
        words(c, x, 1.2, "which densities?")
    words(c, 6.72, 4.85, "both:")
    words(c, 6.72, 4.25, "5000 km")
    words(c, 6.72, 3.7, r"3.0 $\times\ 10^{24}$ kg")
    words(c, 6.72, 3.15, "$k = 0.36$")
    says(c, 13.35, 0.3, "invented")


@figure("e4-01-summary-a-weighed-core", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="In the middle a cut Earth with its core. Four cards around it with arrows to it: density 5513, so something heavy is inside; turning number 0.3307, so it sits in the middle; waves, so the border lies at 2890 kilometres and the outer core is liquid; stones from the sky, so the core has 80 to 90 percent iron.")
def summary(c):
    """E4, Chapter 1, fig:wtc-summary."""
    page(c, FULL, 3.4)
    x, y = 6.72, 4.3
    planet(c, x, y, 1.7, Q, INNER / EARTH)
    words(c, x, y + 1.28, "stone")
    words(c, x, y + 0.6, "core")
    for x0, x1, y0, head, lines, colour, p, q in (
            (0.1, 4.6, 5.0, "weigh it", ["5513 kg/m³:", "too heavy for its stones"], CRUST, (4.65, 6.1), (5.25, 5.35)),
            (8.85, 13.35, 5.0, "turn it", ["0.3307, not 0.4:", "the weight is inside"], MELT, (8.8, 6.1), (8.2, 5.35)),
            (0.1, 4.6, 0.95, "listen", ["a border at 2890 km,", "liquid below it"], AIR, (4.65, 2.5), (5.25, 3.25)),
            (8.85, 13.35, 0.95, "look at the sky", ["the recipe says how", "much iron is missing"], ROCK, (8.8, 2.5), (8.2, 3.25))):
        card(c, x0, y0, x1, y0 + 2.45, head, colour=colour, share=0.9)
        words(c, (x0 + x1) / 2, y0 + 1.0, lines, line=0.5)
        arrow(c, p, q, colour=colour, width=2.2)
    words(c, x, 1.75, ["the rest is", "in the core:"])
    words(c, x, 0.55, r"80 to 90 \% iron", colour=IRON)

