"""P8, Chapter 12: the figures that show the real colours of a soap film."""

from _p8_12 import BACK, BLUE, FILL, FULL, GREY, MAIN, ORANGE, WATER, Paper, arrow, figure, math, page, says, smooth, tint, words
from _p8_12_colour import INDEX, back, colour, dark

COLOURS = "real"
PURE = ((450, "#2563EB", "blue, 450 nm"), (550, "#15803D", "green, 550 nm"), (650, "#DC2626", "red, 650 nm"))


@figure("p8-12-colours-of-a-film", size=(FULL, 3.05), kind="graph",
        alt="A band of colours over a scale of thickness from 0 to 600 nm: black, grey, white near 100, straw yellow, brown, purple near 195, blue, green, yellow, pink near 375, blue, green near 490, pink. "
            "Below, three waves for blue, green and red light, each zero at zero thickness and with its first top at 84, 103 and 122 nm.")
def colours(c):
    page(c, FULL, 3.05)
    x0, x1 = 1.5, 13.0

    def at(h):
        return x0 + (x1 - x0) * h / 600
    for k in range(200):
        c.path([(at(3 * k), 5.2), (at(3 * k + 3.4 if k < 199 else 600), 5.2), (at(3 * k + 3.4 if k < 199 else 600), 6.6), (at(3 * k), 6.6)], closed=True, color=None, fill=colour(3 * k + 1.5), layer=BACK)
    c.path([(x0, 5.2), (x1, 5.2), (x1, 6.6), (x0, 6.6)], closed=True, color="ink", width=0.9)
    words(c, 1.5, 7.15, "white light on the film", pos="right")
    for h, t in ((12, "black"), (95, "white"), (195, "purple"), (290, "green"), (375, "pink"), (430, "blue")):
        words(c, at(h) + (0.12 if h == 12 else 0), 5.9, t, colour="white" if dark(h) else "black", size="small")
    p = Paper(c, (x0, x1), (1.25, 4.3), (0, 600), (0, 9))
    p.left([0, 4, 8], "light that comes back, in percent")
    p.bottom([0, 100, 200, 300, 400, 500, 600], "thickness of the film, in nm")
    for w, k, t in PURE:
        p.curve(lambda h, w=w: 100 * back(h, w), 0, 600, 240, color=k, width=1.8)
    for (w, k, t), x in zip(PURE, (7.0, 9.3, 11.75), strict=True):
        words(c, x, 4.62, t, colour=k, size="small")
    says(c, 13.35, 7.15, "computed")


@figure("p8-12-black-film", size=(FULL, 2.85), kind="drawing",
        alt="Two panels. Left, a film of 103 nm: two waves that come back are in step, and together they make a high wave. Right, a film of 5 nm: the two waves are opposite, and together they make almost a "
            "flat line. A white patch stands beside the first, a black one beside the second.")
def black_film(c):
    page(c, FULL, 2.85)
    for x, h, t in ((0.15, 103, "103 nm: bright"), (6.95, 5, "5 nm: black")):
        words(c, x + 3.2, 6.85, t)
        late = 2 * math.pi * 2 * INDEX * h / 550
        c.path([(x + 5.35, 0.5), (x + 5.35 + (0.75 if h > 50 else 0.1), 0.5), (x + 5.35 + (0.75 if h > 50 else 0.1), 6.35), (x + 5.35, 6.35)], closed=True, color="ink", width=0.8, fill=tint(WATER, 0.55), layer=FILL)
        arrow(c, (x + 2.2, 6.05), (x + 5.3, 6.05), "ink", 1.6)
        words(c, x + 1.1, 6.05, "light")
        rows = ((4.95, "from the front, turned over", lambda u: -math.cos(u), ORANGE), (3.3, "from the back, " + ("half a wave late" if h > 50 else "hardly late"), lambda u, d=late: math.cos(u - d), BLUE),
                (1.35, "together", lambda u, d=late: -math.cos(u) + math.cos(u - d), "ink"))
        for y, say, f, k in rows:
            c.segment((x + 0.15, y - 0.12), (x + 5.2, y - 0.12), color="light", width=0.8, layer=BACK)
            c.path([(x + 0.35 + 4.75 * i / 160, y - 0.12 + 0.36 * f(2 * math.pi * 2.5 * i / 160)) for i in range(161)], color=k, width=2.0)
            words(c, x + 0.15, y + (0.52 if y > 2 else 0.88), say, pos="right", colour=k, size="small")
        c.path([(x + 5.35, 0.02), (x + 6.35, 0.02), (x + 6.35, 0.4), (x + 5.35, 0.4)], closed=True, color="ink", width=0.8, fill=colour(h), layer=MAIN)
        words(c, x + 5.2, 0.2, "what one sees", pos="left", size="small", colour="mutedtext")
    c.segment((6.75, 0.1), (6.75, 6.9), color=GREY, width=0.6)


BANDS = ((0.25, 10), (0.9, 95), (1.3, 135), (1.9, 195), (2.3, 230), (3.1, 290), (4.1, 375), (4.8, 430), (5.6, 490))


@figure("p8-12-problem-soap-bands", size=(FULL, 3.0), kind="drawing",
        alt="An upright frame, 4 cm wide and 6 cm high, with a soap film in it. From the top down its bands are black, white, straw yellow, purple, blue, green, pink, blue and green. A ruler stands beside it.")
def bands(c):
    page(c, FULL, 3.0)
    x0, top = 4.6, 6.95

    def thick(d):
        pts = [(0.0, 5.0), *BANDS, (6.0, 520)]
        for (a, p), (b, q) in zip(pts, pts[1:], strict=False):
            if a <= d <= b:
                return p + (q - p) * (d - a) / (b - a)
        raise ValueError(d)
    n = 200
    for k in range(n):
        d = 6 * k / n
        e = min(6.0, d + 6 / n + 0.012)
        c.path([(x0, top - d), (x0 + 4, top - d), (x0 + 4, top - e), (x0, top - e)], closed=True, color=None, fill=colour(thick(d)), layer=BACK)
    c.path([(x0, top), (x0 + 4, top), (x0 + 4, top - 6), (x0, top - 6)], closed=True, color="ink", width=2.4)
    for k in range(7):
        c.segment((x0 + 4.35, top - k), (x0 + 4.65, top - k), width=0.9)
        words(c, x0 + 4.85, top - k, str(k), pos="right", size="small")
    c.segment((x0 + 4.35, top), (x0 + 4.35, top - 6), width=0.9)
    words(c, x0 + 5.45, top, "cm from the top", pos="right", size="small", colour="mutedtext")
    for d, t in zip((q for q, _ in BANDS), ("black", "white", "straw yellow", "purple", "blue", "green", "pink", "blue", "green"), strict=True):
        words(c, x0 - 0.25, top - d - (0.12 if d == 2.3 else 0), t, pos="left", size="small")
    words(c, x0 + 2, 0.5, "4 cm wide", size="small", colour="mutedtext")


assert smooth
