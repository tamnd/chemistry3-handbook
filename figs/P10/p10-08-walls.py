"""P10, Chapter 8: seats on a wall, and how many guests there are for them."""

from _p10_inv import BACK, BLUE, FILL, FINE, FULL, GLASS, GREEN, GREY, HOT, INK, VIOLET, WATER, Plot, beaker, bold, bottle, card, dot, figure, ion, math, np, page, power, sci, spread, tint, wall, words

PER_CM2 = 4.9e14                         # seats on one square centimetre
SEATS = 50 * PER_CM2


def on_wall(n, seats=SEATS):
    """The share of n ions that sit on a wall with one kind of seat. The binding holds half of a trace."""
    free = 0.5 * ((n - 2 * seats) + math.sqrt((n - 2 * seats) ** 2 + 4 * n * seats))
    return 1 - free / n


def water(c, x0, y0, x1, y1):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=WATER, color=None, layer=BACK)


@figure("p10-08-more-seats-than-guests", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Two pieces of glass, each with twelve small hollows for ions. Left, a trace: four orange ions, two sit in hollows and two float in the water, ten hollows are free. Right, a weighable amount: each of the twelve hollows has an ion, and thirty more float in the water above.")
def seats(c):
    """P10, Chapter 8, fig:inv-more-seats."""
    page(c, FULL, 2.7)
    rng = np.random.default_rng(5)
    for k, (head, foot) in enumerate((("a trace", "2 of 4 sit, 10 seats are free"), ("a weighable amount", "12 of 42 sit, no seat is free"))):
        x0, x1 = 0.1 + 6.78 * k, 6.55 + 6.78 * k
        water(c, x0, 1.55, x1, 6.1)
        at = wall(c, x0, x1, 1.55, 12)
        words(c, (x0 + x1) / 2, 6.5, bold(head))
        words(c, (x0 + x1) / 2, 0.45, foot)
        words(c, x0 + 0.1, 1.17, "glass", pos="right", size=FINE)
        sit = (3, 8) if k == 0 else range(12)
        for n in sit:
            ion(c, at[n][0], at[n][1], r=0.165, hot=k == 0)
        free = ((x0 + 1.4, 4.7), (x0 + 5.0, 3.6)) if k == 0 else spread(rng, (x0 + 0.25, 2.15, x1 - 0.25, 5.85), 30, 0.5)
        for p in free:
            ion(c, *p, r=0.165, hot=k == 0)


@figure("p10-08-a-gram-does-not-notice", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A curve of the share on the wall, in percent, against the number of ions from ten to the 12 to ten to the 20. It is flat at 50 percent up to about ten to the 15, falls through 38 percent at the vertical line of 2.45 times ten to the 16 seats, and is near 2 percent at ten to the 18. The words say that it is a model.")
def gram(c):
    """P10, Chapter 8, fig:inv-gram."""
    for n, v in ((1e15, 0.495), (1e16, 0.4495), (SEATS, 0.382), (1e17, 0.188), (1e18, 0.0239), (1e19, 0.0024)):
        assert abs(on_wall(n) - v) < 6e-4, (n, on_wall(n))
    page(c, FULL, 3.0)
    f = Plot(c, (1.2, 1.45, 13.0, 6.95), (12, 20), (0, 60))
    f.axes(yticks=(0, 10, 20, 30, 40, 50, 60), ylabel="share on the wall, \\%")
    for e in range(12, 21):
        u = f.at(e, 0)[0]
        c.segment((u, 1.36), (u, 1.45), color=INK, width=0.6)
        words(c, u, 1.08, power(e), size=FINE, tick=True)
    words(c, 7.1, 0.4, "ions in the bottle")
    s = math.log10(SEATS)
    f.upright(s)
    xs = np.linspace(12, 20, 300)
    f.points(xs, [100 * on_wall(10**x) for x in xs], color=BLUE, width=1.8)
    f.text(s + 0.12, 56, "as many ions as seats,", pos="right")
    f.text(s + 0.12, 51.5, sci(SEATS), pos="right")
    f.text(13.6, 45, "a fixed share", color=BLUE)
    f.text(18.75, 12, "a fixed number", color=BLUE)
    f.text(12.15, 57, "a model", pos="right", color=GREY)


@figure("p10-08-error-less-of-the-same", size=(FULL, 2.8), aspect="auto", kind="particles",
        alt="The same row of nine hollows twice. Upper row: a crowd of 40 grey ions in the water, all hollows are full, and the crowd looks as before. Lower row: three orange ions, all three sit in hollows, six hollows are free, and the water is empty.")
def same(c):
    """P10, Chapter 8, fig:inv-error-less."""
    page(c, FULL, 2.8)
    rng = np.random.default_rng(8)
    for k, y in enumerate((4.35, 0.75)):
        water(c, 0.2, y, 8.6, y + 2.6)
        at = wall(c, 0.2, 8.6, y, 9, depth=0.45)
        for n in (range(9) if k == 0 else (1, 4, 7)):
            ion(c, *at[n], r=0.165, hot=k == 1)
        if k == 0:
            for p in spread(rng, (0.45, y + 0.55, 8.35, y + 2.4), 40, 0.47):
                ion(c, *p, r=0.165)
        text = ((bold("many ions"), "49 in all, 9 sit.", "The water still has", "nearly all of them."), (bold("three ions"), "3 in all, 3 sit.", "The water has none.", "Six seats are free."))[k]
        for j, s in enumerate(text):
            words(c, 8.95, y + 2.15 - 0.55 * j, s, pos="right")


@figure("p10-08-dust-and-filter", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Four fields with places where a trace can hide, each with orange dots. A grain of dust 10 micrometres wide with 1.5 thousand million seats. The fibres of a filter, 500 square centimetres, 2.5 times ten to the 17 seats. The tip of a pipette, 2 square centimetres, 9.8 times ten to the 14. The ring at the edge of the water, 1 square centimetre, 4.9 times ten to the 14.")
def dust(c):
    """P10, Chapter 8, fig:inv-dust."""
    page(c, FULL, 2.7)
    grain = math.pi * 1e-3**2
    areas = (grain, 500, 2, 1)
    assert 1.5e9 < grain * PER_CM2 < 1.6e9
    rng = np.random.default_rng(4)
    for k, (head, size, area) in enumerate(zip(("a grain of dust", "a filter", "a pipette tip", "the water line"), ("10 µm wide", "500 cm² of fibre", "2 cm² inside", "1 cm² of glass"), areas, strict=True)):
        x0 = 0.08 + 3.35 * k
        m = x0 + 1.625
        card(c, x0, 0.08, x0 + 3.25, 6.78)
        words(c, m, 6.4, bold(head))
        words(c, m, 1.45, size, color=GREY)
        words(c, m, 0.95, sci(area * PER_CM2), color=INK)
        words(c, m, 0.5, "seats", color=INK)
        if k == 0:
            rough = [1.18, 1.05, 1.2, 1.0, 1.16, 1.1, 0.98, 1.2, 1.08, 1.15, 1.02, 1.12]
            pts = [(m + r * math.cos(2 * math.pi * j / 12), 3.95 + r * math.sin(2 * math.pi * j / 12)) for j, r in enumerate(rough)]
            c.polygon(pts, fill="#D8C7A3", color=INK, width=1.0, layer=FILL)
            for j in range(0, 12):
                ion(c, m + 1.1 * rough[j] * math.cos(2 * math.pi * j / 12), 3.95 + 1.1 * rough[j] * math.sin(2 * math.pi * j / 12), r=0.1, hot=True)
        elif k == 1:
            for _ in range(15):
                a, y = math.pi * rng.random(), 2.6 + 2.7 * rng.random()
                u = m + 1.25 * (rng.random() - 0.5)
                bow = [(u + s * math.cos(a), y + 0.45 * s * math.sin(a) + 0.12 * math.sin(3 * s)) for s in np.linspace(-0.75, 0.75, 15)]
                c.path(bow, color="#A8A29E", width=2.0)
                ion(c, *bow[int(15 * rng.random())], r=0.1, hot=True)
        elif k == 2:
            c.polygon([(m - 0.5, 5.8), (m + 0.5, 5.8), (m + 0.36, 3.9), (m + 0.13, 2.1), (m - 0.13, 2.1), (m - 0.36, 3.9)], fill=WATER, color=INK, width=1.2, layer=FILL)
            for y, s in ((5.5, 1), (4.9, -1), (4.3, 1), (3.7, -1), (3.2, 1), (2.7, -1), (2.3, 1)):
                half = 0.13 + (y - 2.1) / 1.8 * 0.23 if y < 3.9 else 0.36 + (y - 3.9) / 1.9 * 0.14
                ion(c, m + s * (half - 0.09), y, r=0.09, hot=True)
        else:
            beaker(c, m - 1.1, 2.2, 2.2, 3.4, level=0.62)
            for j in range(9):
                ion(c, m - 0.96 + 0.24 * j, 2.2 + 0.62 * 3.4 + (0.05 if j % 2 else -0.03), r=0.09, hot=True)


@figure("p10-08-plain-element-first", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Three pieces of a wall, each with six hollows and the same three orange ions. Left: the hollows were free, and the orange ions sit in them. Middle: grey ions of the plain element fill all hollows, and the orange ones float in the water. Right: each orange ion has a violet coat around it, floats, and all hollows stay free.")
def first(c):
    """P10, Chapter 8, fig:inv-plain-first."""
    page(c, FULL, 2.6)
    for k, (head, foot) in enumerate((("free seats", "the trace sits down"), ("plain element first", "the seats are taken"), ("a coat for the ion", "it does not fit a seat"))):
        x0 = 0.1 + 4.48 * k
        x1 = x0 + 4.3
        water(c, x0, 1.55, x1, 5.7)
        at = wall(c, x0, x1, 1.55, 6, r=0.2)
        words(c, (x0 + x1) / 2, 6.15, bold(head))
        words(c, (x0 + x1) / 2, 0.5, foot)
        if k == 0:
            for n in (0, 2, 5):
                ion(c, *at[n], r=0.185, hot=True)
        elif k == 1:
            for p in at:
                ion(c, *p, r=0.185)
            for u, v in ((0.6, 4.9), (1.6, 3.4), (2.6, 5.0), (3.7, 3.2), (3.7, 4.6), (0.6, 2.8), (2.6, 2.7)):
                ion(c, x0 + u, v, r=0.185)
        if k:
            for u, v in ((1.2, 4.3), (3.15, 4.0), (1.9, 2.55)):
                if k == 2:
                    c.circle((x0 + u, v), 0.46, fill=tint(VIOLET, 0.8), color=VIOLET, width=1.0)
                    for t in range(6):
                        a = math.pi * t / 3
                        dot(c, x0 + u + 0.34 * math.cos(a), v + 0.34 * math.sin(a), color=VIOLET, r=0.06)
                ion(c, x0 + u, v, r=0.185, hot=True)


@figure("p10-08-check-where-is-the-loss", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Four things in a row with arrows between them and a number of counts per minute below each. At the start 2000 in the solution. On the wall of the bottle 560, on the filter 340, in the pipette 90, and in the water at the end 1000.")
def loss(c):
    """P10, Chapter 8, fig:inv-check-loss."""
    page(c, FULL, 2.3)
    words(c, 0.95, 4.2, bold("at the start"))
    words(c, 0.95, 3.2, bold("2000"), size="large")
    words(c, 0.95, 2.6, "in the solution")
    c.arrow((2.15, 3.2), (2.85, 3.2), color=GREY, width=1.5)
    parts = ((3.95, "bottle wall", "560"), (6.7, "filter", "340"), (9.35, "pipette", "90"), (12.1, "water at the end", "1000"))
    bottle(c, 3.2, 2.1, 1.5, 2.9, level=0.8)
    c.polygon([(5.85, 4.4), (7.55, 4.4), (6.82, 3.2), (6.82, 2.3), (6.58, 2.3), (6.58, 3.2)], fill="white", color=INK, width=1.3)
    c.polygon([(6.05, 4.3), (7.35, 4.3), (6.76, 3.32), (6.64, 3.32)], fill="#EFE9DC", color=GREY, width=0.8)
    c.polygon([(9.17, 5.0), (9.53, 5.0), (9.53, 3.1), (9.4, 2.2), (9.3, 2.2), (9.17, 3.1)], fill=WATER, color=INK, width=1.2)
    beaker(c, 11.4, 2.1, 1.4, 1.9, level=0.7)
    for x in (5.2, 8.1, 10.4):
        c.arrow((x - 0.2, 3.2), (x + 0.4, 3.2), color=GREY, width=1.5)
    for x, name, v in parts:
        words(c, x, 1.55, name)
        words(c, x, 0.95, bold(v), size="large")
    words(c, 8.0, 0.35, "counts per minute", color=GREY)


@figure("p10-08-problem-three-walls", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Three things with the surface that is wet: a small tube with 8 square centimetres, a bottle with 50 square centimetres, and a round filter with 500 square centimetres of fibre.")
def vessels(c):
    """P10, Chapter 8, fig:inv-problem-vessels."""
    page(c, FULL, 2.4)
    c.polygon([(1.85, 1.7), (2.0, 1.4), (2.25, 1.4), (2.4, 1.7), (2.4, 3.9), (1.85, 3.9)], fill=WATER, color=None, layer=FILL)
    c.path([(1.75, 5.0), (1.85, 4.9), (1.85, 1.7), (2.0, 1.4), (2.25, 1.4), (2.4, 1.7), (2.4, 4.9), (2.5, 5.0)], color=INK, width=1.5)
    c.segment((1.85, 3.9), (2.4, 3.9), color=BLUE, width=0.7)
    bottle(c, 5.6, 1.4, 2.2, 4.1, level=0.8)
    c.circle((11.3, 3.3), 1.75, fill="#F3EEE2", color=INK, width=1.3)
    rng = np.random.default_rng(2)
    for _ in range(70):
        a, r = 2 * math.pi * rng.random(), 1.45 * math.sqrt(rng.random())
        t = math.pi * rng.random()
        u, v = 11.3 + r * math.cos(a), 3.3 + r * math.sin(a)
        c.segment((u - 0.25 * math.cos(t), v - 0.25 * math.sin(t)), (u + 0.25 * math.cos(t), v + 0.25 * math.sin(t)), color="#A8A29E", width=0.8)
    for x, name, area in ((2.12, "small tube", "8 cm²"), (6.7, "small bottle", "50 cm²"), (11.3, "paper filter", "500 cm² of fibre")):
        words(c, x, 0.9, bold(name))
        words(c, x, 0.4, area)
