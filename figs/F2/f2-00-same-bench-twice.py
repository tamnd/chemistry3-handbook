"""F2, Preface, fig:f2-same-bench. One bench as a visitor sees it and as a chemist sees it."""

from _f2_01 import HOT, STEEL, WATER, number, table, words

from chb.figlib import FULL, figure, tint

COLOURS = "real"
GLASS = "#3B78A8"
TOP = 1.0
LEFT = ["a round glass on a stand", "a machine that is switched off", "two bottles with a clear liquid", "a glass of water?"]
RIGHT = ["the clamp does not touch the neck", "the plate is off, and still hot", "the left bottle has no cap", "a clear liquid with no name"]


def flask(c, x, y, r=0.62):
    c.circle((x, y + r), r, fill="white", color="ink", width=1.0)
    c.polygon([(x - 0.17, y + 1.9 * r), (x + 0.17, y + 1.9 * r), (x + 0.17, y + 1.9 * r + 0.75), (x - 0.17, y + 1.9 * r + 0.75)], fill="white", color=None)
    for s in (-1, 1):
        c.segment((x + 0.17 * s, y + 1.93 * r), (x + 0.17 * s, y + 1.9 * r + 0.75), width=1.0)
    c.polygon([(x - 0.55, y + 0.36), (x - 0.42, y + 0.17), (x - 0.16, y + 0.03), (x + 0.16, y + 0.03), (x + 0.42, y + 0.17), (x + 0.55, y + 0.36)],
              fill=tint(WATER, 0.6), color=None)


def bottle(c, x, y, label, cap):
    c.polygon([(x - 0.55, y), (x + 0.55, y), (x + 0.55, y + 1.35), (x + 0.17, y + 1.62), (x + 0.17, y + 1.9), (x - 0.17, y + 1.9), (x - 0.17, y + 1.62),
               (x - 0.55, y + 1.35)], fill=tint(WATER, 0.85), color="ink", width=1.0)
    if cap:
        c.rounded_rect(x - 0.22, y + 1.86, x + 0.22, y + 2.1, 0.04, fill=STEEL, color=STEEL, width=0.6)
    c.polygon([(x - 0.55, y + 0.35), (x + 0.55, y + 0.35), (x + 0.55, y + 1.0), (x - 0.55, y + 1.0)], fill="white", color="ink", width=0.6)
    c.text((x, y + 0.68), label, size="footnotesize", gap=0)


def bench(c, x0, sees):
    """The bench with its left end at x0. `sees` draws the marks of the chemist."""
    table(c, x0, x0 + 6.4, TOP, floor=0.15)
    x = x0 + 1.75
    if sees:
        for dx, up in ((0.28, 0.56), (0.62, 0.5), (0.95, 0.5)):
            c.circle((x0 + 3.65 - dx - 0.35, TOP + 0.1 + up * 0.5), 0.33, fill=tint(HOT, 0.75), color=None)
        for u, v in ((0.0, 2.02), (-0.32, 1.8), (-0.6, 1.4), (-0.66, 0.9)):
            c.circle((x0 + 3.65 + u, TOP + v), 0.24, fill=tint(HOT, 0.75), color=None)
    c.rounded_rect(x - 0.95, TOP, x + 0.95, TOP + 0.45, 0.06, fill=tint(STEEL, 0.75), color="ink", width=0.8)
    c.rounded_rect(x - 0.8, TOP + 0.45, x + 0.8, TOP + 0.57, 0.03, fill=HOT if sees else tint(STEEL, 0.4), color=HOT if sees else "ink", width=0.7)
    c.circle((x + 0.6, TOP + 0.22), 0.1, fill="white", color="ink", width=0.7)
    flask(c, x, TOP + 0.6)
    rod = x0 + 0.45
    c.rounded_rect(x0 + 0.1, TOP, x0 + 0.78, TOP + 0.1, 0.03, fill=STEEL, color=None)
    c.segment((rod, TOP + 0.1), (rod, TOP + 3.2), color=STEEL, width=2.2)
    y = TOP + 2.25
    c.segment((rod, y), (x - 0.75, y), color=HOT if sees else STEEL, width=1.8)
    for s in (-1, 1):
        c.path([(x - 0.75, y), (x - 0.62, y + 0.3 * s), (x - 0.32, y + 0.34 * s)], color=HOT if sees else STEEL, width=1.6)
    bottle(c, x0 + 3.65, TOP, "acetone", False)
    bottle(c, x0 + 4.97, TOP, "water", True)
    g = x0 + 5.98
    c.polygon([(g - 0.28, TOP), (g + 0.28, TOP), (g + 0.28, TOP + 0.5), (g - 0.28, TOP + 0.5)], fill=tint(WATER, 0.6), color=None)
    c.path([(g - 0.28, TOP + 0.85), (g - 0.28, TOP), (g + 0.28, TOP), (g + 0.28, TOP + 0.85)], color=GLASS, width=1.2)
    if sees:
        number(c, (x0 + 0.95, y + 0.5), 1, colour=HOT)
        number(c, (x - 1.22, TOP + 0.72), 2, colour=HOT)
        number(c, (x0 + 3.65, TOP + 2.55), 3, colour=HOT)
        number(c, (g, TOP + 1.2), 4, colour=HOT)


@figure("f2-00-same-bench-twice", size=(FULL, 2.75), kind="drawing",
        alt="Two drawings of one bench: a flask over a hot plate with a clamp round its neck, two bottles, acetone and water, and a glass. In the right "
            "drawing four marks: the clamp does not touch the neck, the plate is still hot, vapour runs from the open acetone bottle down and along "
            "the bench to the plate, and the glass has no label.")
def twice(c):
    c.view(0, 13.4, -2.25, 4.75)
    for x0, title, lines in ((0.0, "a visitor sees", LEFT), (7.0, "a chemist sees", RIGHT)):
        c.text((x0 + 3.2, 4.5), title, color="accent", gap=0)
        bench(c, x0, x0 > 0)
        for i, line in enumerate(lines):
            y = -0.35 - 0.5 * i
            if x0:
                number(c, (x0 + 0.3, y), i + 1, colour=HOT)
            words(c, x0 + 0.65, y, line, pos="right", size="small")
