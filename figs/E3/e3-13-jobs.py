"""E3, Chapter 13, Section 3 and the first problem: a lemonade with four additives, four foods with one additive less, nitrite, a label."""

from _e3_13 import (
    COLD,
    FAT_LIGHT,
    FULL,
    GREY,
    GUARD,
    HEAT,
    INK,
    MOULD,
    ORANGE,
    RED,
    SMALL,
    WATER,
    YELLOW,
    atom,
    figure,
    label,
    lines,
    math,
    named,
    page,
    panel,
    rows,
    tint,
    way,
    words,
)


def flask(c, x, y, h=2.4, w=0.95, fill="#FEF3C7", color=INK):
    """A bottle with a drink that stands with its middle on (x, y)."""
    a, n = w / 2, 0.16 * w
    body = [(x - a, y), (x + a, y), (x + a, y + 0.6 * h), (x + n, y + 0.8 * h), (x + n, y + h), (x - n, y + h), (x - n, y + 0.8 * h), (x - a, y + 0.6 * h)]
    if fill:
        c.polygon([(x - a, y), (x + a, y), (x + a, y + 0.55 * h), (x - a, y + 0.55 * h)], fill=fill, color=None)
    c.polygon(body, color=color, width=1.3)
    c.polygon([(x - 1.5 * n, y + h), (x + 1.5 * n, y + h), (x + 1.5 * n, y + 1.09 * h), (x - 1.5 * n, y + 1.09 * h)], fill="#9CA3AF", color=INK, width=0.9)


@figure("e3-13-jobs-in-a-lemonade", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A bottle of lemonade in the middle at the top with lines to four cards. Acid E330: without it flat, sweet and less protected. "
            "Antioxidant E300: without it the aroma and the colour fade. Preservative E202: without it a yeast can grow after the "
            "bottle was opened. Colour E160a: without it the drink looks like water.")
def lemonade(c):
    page(c, FULL, 3.0)
    flask(c, 6.73, 4.55, 2.5, 1.15, tint(ORANGE, 0.55))
    words(c, 5.6, 5.5, "lemonade, invented", pos="left", color=GREY)
    cards = (("Acid", "E330", ["flat, sweet and", "less protected"], YELLOW), ("Antioxidant", "E300", ["aroma and colour", "fade"], GUARD),
             ("Preservative", "E202", ["a yeast can start", "once it is open"], COLD), ("Colour", "E160a", ["it looks", "like water"], ORANGE))
    for k, (job, number, more, color) in enumerate(cards):
        x = 1.75 + 3.32 * k
        c.path([(6.73, 4.5), (6.73, 4.15), (x, 4.15), (x, 3.72)], color=GREY, width=1.0)
        c.rounded_rect(x - 1.55, 2.35, x + 1.55, 3.7, 0.12, fill=tint(color, 0.85), color=color, width=1.3)
        words(c, x, 3.3, rf"\textbf{{{job}}}")
        words(c, x, 2.75, number)
        words(c, x, 1.75, "without it", color=GREY, size=SMALL)
        lines(c, x, 0.95, more)


@figure("e3-13-check-leave-it-out", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four panels with the numbers 1 to 4. 1, a slice of bread with green spots. 2, a bottle of salad dressing with a yellow layer on a "
            "clear one. 3, three pale sweets. 4, a salt shaker with one hard lump and no loose grains.")
def leave(c):
    page(c, FULL, 2.6)
    for k, name in enumerate(("sliced bread", "salad dressing", "sweets", "table salt")):
        a = 0.2 + 3.32 * k
        x = a + 1.55
        panel(c, a, 1.0, a + 3.1, 5.6)
        words(c, x, 6.1, rf"\textbf{{{k + 1}}}")
        words(c, x, 0.5, name)
        if k == 0:
            c.polygon([(x - 0.95, 2.0), (x + 0.95, 2.0), (x + 0.95, 3.7), (x + 1.1, 4.15), (x + 0.8, 4.55), (x - 0.8, 4.55), (x - 1.1, 4.15), (x - 0.95, 3.7)], fill="#FDE8C8", color="#92400E", width=2.2)
            for dx, dy, r in ((-0.4, 2.6, 0.22), (-0.15, 2.8, 0.17), (0.5, 3.75, 0.25), (0.3, 3.95, 0.14), (0.45, 2.45, 0.1)):
                c.circle((x + dx, dy), r, fill=tint(MOULD, 0.35), color=MOULD, width=0.8)
        elif k == 1:
            c.polygon([(x - 0.65, 1.7), (x + 0.65, 1.7), (x + 0.65, 2.7), (x - 0.65, 2.7)], fill=tint(WATER, 0.75), color=None)
            c.polygon([(x - 0.65, 2.7), (x + 0.65, 2.7), (x + 0.65, 3.55), (x - 0.65, 3.55)], fill=FAT_LIGHT, color=None)
            flask(c, x, 1.7, 3.0, 1.3, None)
            c.segment((x - 0.65, 2.7), (x + 0.65, 2.7), color=INK, width=0.9)
        elif k == 2:
            for dx, dy in ((-0.74, 2.6), (0.74, 2.6), (0.0, 3.7)):
                for s in (-1, 1):
                    c.polygon([(x + dx + s * 0.38, dy), (x + dx + s * 0.62, dy + 0.24), (x + dx + s * 0.62, dy - 0.24)], fill="white", color=GREY, width=1.0)
                c.circle((x + dx, dy), 0.38, fill="#F9FAFB", color=GREY, width=1.3)
        else:
            c.polygon([(x - 0.6, 1.7), (x + 0.6, 1.7), (x + 0.45, 3.7), (x - 0.45, 3.7)], fill="white", color=INK, width=1.3)
            c.polygon([(x - 0.45, 3.7), (x + 0.45, 3.7), (x + 0.3, 4.4), (x - 0.3, 4.4)], fill="#9CA3AF", color=INK, width=1.1)
            for d in (-0.13, 0.0, 0.13):
                c.circle((x + d, 4.2), 0.035, fill=INK, color=INK, width=0.3)
            c.polygon([(x - 0.45, 1.8), (x + 0.4, 1.8), (x + 0.42, 2.3), (x + 0.22, 2.75), (x - 0.05, 2.6), (x - 0.25, 2.85), (x - 0.46, 2.4)], fill="#E5E7EB", color=GREY, width=1.1)


@figure("e3-13-two-sides-of-nitrite", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="In the middle a sausage from a factory with the ion nitrite, NO2 minus. Three arrows. To the left, it holds back Clostridium botulinum, "
            "and the arrow ends in a bar. Upwards, NO sits on the iron of the pigment and the ham stays pink. To the right, with "
            "amines and great heat nitrosamines can form, and some cause cancer. A pair of scales stands at the bottom.")
def nitrite(c):
    page(c, FULL, 3.1)
    x, y = 6.73, 3.55
    pts = []
    for k in range(61):
        t = math.radians(6 * k)
        pts.append((x + 1.75 * abs(math.cos(t)) ** 0.7 * (1 if math.cos(t) >= 0 else -1), y + 0.72 * math.sin(t)))
    c.polygon(pts, fill="#FDA4AF", color="#9F1239", width=1.6)
    for s in (-1, 1):
        c.segment((x + s * 1.72, y), (x + s * 1.98, y + 0.15), color="#9F1239", width=2.0)
        c.segment((x + s * 1.72, y), (x + s * 1.98, y - 0.15), color="#9F1239", width=2.0)
    atom(c, x, y, "NO_2^-", INK)
    c.segment((4.6, y), (3.95, y), color=GUARD, width=2.4)
    c.segment((3.95, y - 0.35), (3.95, y + 0.35), color=GUARD, width=2.4)
    named(c, 2.0, 5.6, "holds back", [r"\textit{Clostridium botulinum},", "the maker of a", "strong poison"], GUARD)
    for dx, dy, t in ((1.0, 3.25, 20), (2.0, 2.85, -30), (2.9, 3.2, 50)):
        a = math.radians(t)
        c.segment((dx - 0.3 * math.cos(a), dy - 0.3 * math.sin(a)), (dx + 0.3 * math.cos(a), dy + 0.3 * math.sin(a)), color=tint(HEAT, 0.3), width=6.0)
    way(c, (x, 4.4), (x, 5.35), color=RED, width=2.2)
    named(c, x, 7.2, "keeps the colour", ["NO sits on the iron of", "the red pigment"], RED)
    way(c, (8.9, y), (9.7, y), color=HEAT, width=2.2)
    named(c, 11.4, 5.6, "can form", ["nitrosamines, with", "amines in great heat;", "some cause cancer"], HEAT)
    c.text((11.4, 3.5), r"$\mathrm{R_2N{-}N{=}O}$", pos="center", gap=0)
    c.segment((2.0, 1.75), (11.4, 1.75), color=INK, width=2.0)
    c.polygon([(x - 0.35, 1.1), (x + 0.35, 1.1), (x, 1.75)], fill=GREY, color=INK, width=1.0)
    for u, t in ((2.0, "harm if there is too little"), (11.4, "harm if there is too much")):
        c.segment((u, 1.75), (u, 1.3), color=INK, width=1.2)
        words(c, u + (0.6 if u < 5 else -0.6), 0.95, t)
    words(c, x, 0.4, "the law sets a highest amount for the factory", color=GREY)


@figure("e3-13-problem-label", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A label with the words: Tomato soup from a packet. Ingredients: starch, dried tomato, sugar, salt, dried onion, sunflower oil, "
            "flavour enhancer E621, thickener E415, acid E330, colour E160d.")
def problem(c):
    page(c, FULL, 2.5)
    y = label(c, 1.6, 0.3, 11.9, 6.0, "Tomato soup from a packet")
    rows(c, 2.0, y - 0.15, [r"Ingredients: starch, dried tomato 9\,\%, sugar, salt,", r"dried onion, sunflower oil,", r"flavour enhancer \textbf{E621},", r"thickener \textbf{E415},", r"acid \textbf{E330}, colour \textbf{E160d}."], step=0.72)
    c.rounded_rect(9.6, 0.75, 11.4, 2.9, 0.1, fill=tint(RED, 0.75), color=RED, width=1.2)
    words(c, 10.5, 1.85, r"\textbf{Soup}", color=RED)
