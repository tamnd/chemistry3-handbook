"""F5, Chapter 4, Section 5: the lightness of colours, and one plot as other eyes see it."""

from _f5_04 import (
    BLUE, CHOSEN, FINE, GREEN, ORANGE, RAW, RED, STRUT, YELLOW, Axes, box, grey, lightness, marks, math, page, rgb, seen,
)

from chb.figlib import FULL, figure

RATES = (0.006, 0.016, 0.045)                               # in 1/s, the lamp far away, nearer, and near
OLD, NEW = (RED, GREEN, BLUE), ("#111111", ORANGE, "#0072B2")


def fading(k, t):
    return 0.22 * math.exp(-k * t)


@figure("f5-04-colours-in-grey", size=(FULL, 1.95), kind="graph",
        alt="Six colours in a row and below each one the grey of the same lightness. Yellow 97 is nearly white, full green 88 and full red 53 are light and middle, and dark red 40, dark green 46 and blue 39 are nearly the same grey.")
def in_grey(c):
    page(c, FULL, 1.95)
    colours = (("yellow", YELLOW), ("full green", "#00FF00"), ("full red", "#FF0000"), ("dark green", GREEN), ("dark red", RED), ("blue", BLUE))
    for k, (name, colour) in enumerate(colours):
        x = 1.35 + 1.95 * k
        box(c, x, 2.9, x + 1.7, 4.2, fill=colour, color=None)
        box(c, x, 1.25, x + 1.7, 2.55, fill=grey(colour), color=None)
        c.text((x + 0.85, 4.55), STRUT + name, size=FINE)
        c.text((x + 0.85, 0.85), STRUT + f"{lightness(colour):.0f}")
    c.text((1.15, 3.55), STRUT + "colour", pos="left", gap=0, size=FINE)
    c.text((1.15, 1.9), STRUT + "grey", pos="left", gap=0, size=FINE)
    c.text((0.05, 0.4), STRUT + "lightness, from 0 for black to 100 for white paper", pos="right", gap=0, size=FINE)


def rainbow(v):
    return "#" + "".join(f"{round(255 * min(1, max(0, 1.5 - abs(4 * v - m)))):02X}" for m in (3, 2, 1))


ANCHORS = ("#440154", "#3B528B", "#21918C", "#5EC962", "#FDE725")


def even(v):
    k = min(3, int(4 * v))
    f = 4 * v - k
    return "#" + "".join(f"{round(255 * (a + f * (b - a))):02X}" for a, b in zip(rgb(ANCHORS[k]), rgb(ANCHORS[k + 1])))


assert all(lightness(even((k + 1) / 50)) > lightness(even(k / 50)) for k in range(50))


@figure("f5-04-rainbow-lies", size=(FULL, 2.95), kind="graph",
        alt="A smooth computed hill, first as a line, then as strips of colour. In the rainbow from blue over green and yellow to red the strip shows sharp bands, and its grey copy is light in the middle of each slope and dark at the top. "
            "In a scale with even steps of lightness the strip and its grey copy grow lighter all the way to the top.")
def lies(c):
    page(c, FULL, 2.95)
    x0, x1, n = 3.6, 12.8, 115

    def hill(s):
        return math.exp(-(((s - 0.5) / 0.23) ** 2))

    c.segment((x0, 5.45), (x1, 5.45), color=RAW, width=0.8)
    c.path([(x0 + (x1 - x0) * k / 200, 5.45 + 1.65 * hill(k / 200)) for k in range(201)], color=CHOSEN, width=1.8)
    c.text((3.4, 6.2), STRUT + "the hill", pos="left", gap=0, size=FINE)
    rows = ((4.2, "rainbow", rainbow), (3.05, "the same in grey", lambda v: grey(rainbow(v))), (1.55, "even steps", even), (0.4, "the same in grey", lambda v: grey(even(v))))
    w = (x1 - x0) / n
    for y, words, scale in rows:
        for k in range(n):
            a = x0 + w * k
            box(c, a, y, min(x1, a + 1.4 * w), y + 0.95, fill=scale(hill((k + 0.5) / n)), color=None)
        c.text((3.4, y + 0.47), STRUT + words, pos="left", gap=0, size=FINE)


@figure("f5-04-eyes-of-others", size=(FULL, 2.25), kind="graph",
        alt="One plot with three curves in dark red, dark green and blue, three times. The usual eye sees three colours. An eye without the green cone sees the first two in nearly the same brown. In grey all three look alike.")
def eyes(c):
    page(c, FULL, 2.25)
    for x0, words, look in ((0.75, "the usual eye", lambda q: q), (5.1, "no green cone", lambda q: seen(q, "no green cone")), (9.45, "in grey", grey)):
        a = Axes(c, (x0, 1.1, x0 + 3.4, 4.6), (0, 60), (0, 0.23), marks((0, 30, 60)), marks((0, 0.1, 0.2), 1), "time in s")
        for k, colour in zip(RATES, OLD):
            a.line([(t, fading(k, t)) for t in range(0, 61, 2)], color=look(colour), width=2.2)
        c.text((x0 + 1.7, 5.3), STRUT + words, size=FINE)


@figure("f5-04-letters-and-patterns", size=(FULL, 2.4), kind="graph",
        alt="The same three curves twice. On the left a key in the corner names three colours. On the right each curve has its name at its end and a pattern of its own, solid, dashed and dotted, and there is no key.")
def patterns(c):
    page(c, FULL, 2.4)
    names = ("30 cm", "20 cm", "10 cm")
    for x0, good in ((1.0, 0), (7.3, 1)):
        a = Axes(c, (x0, 1.1, x0 + 4.2, 4.9), (0, 60), (0, 0.23), marks((0, 20, 40, 60)), marks((0, 0.1, 0.2), 1), "time in s", "absorbance")
        for j, (k, name) in enumerate(zip(RATES, names)):
            colour = NEW[j] if good else OLD[j]
            a.line([(t, fading(k, t)) for t in range(0, 61, 2)], color=colour, width=2.2, dash=("solid", "dashed", "dotted")[j] if good else "solid")
            if good:
                p = a(60, fading(k, 60))
                c.text((p[0] + 0.15, p[1] + (0.12 if j == 2 else 0)), STRUT + name, pos="right", gap=0, size=FINE)
            else:
                y = 5.35 - 0.38 * j
                c.segment((x0 + 2.75, y), (x0 + 3.3, y), color=colour, width=2.2)
                c.text((x0 + 3.45, y), STRUT + name, pos="right", gap=0, size=FINE)


@figure("f5-04-check-grey", size=(FULL, 1.3), kind="graph",
        alt="Four pairs of colours, named A to D. A is yellow and dark green, B is blue and dark red, C is black and orange, D is dark green and sky blue.")
def check_grey(c):
    page(c, FULL, 1.3)
    for k, (name, one, two) in enumerate((("A", YELLOW, GREEN), ("B", BLUE, RED), ("C", "#111111", ORANGE), ("D", GREEN, "#56B4E9"))):
        x = 0.7 + 3.15 * k
        box(c, x, 0.4, x + 1.2, 2.2, fill=one, color=None)
        box(c, x + 1.2, 0.4, x + 2.4, 2.2, fill=two, color=None)
        c.text((x + 1.2, 2.7), STRUT + r"\textbf{" + name + "}")
