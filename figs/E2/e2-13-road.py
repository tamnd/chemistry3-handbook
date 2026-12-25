"""E2, Chapter 13: the road of a sample from the river, the hill and the bag to the screen, and what gets in or stays behind."""

from _e2_01 import fish
from _e2_13 import (
    AIR,
    BACK,
    COMPUTED,
    DIRT,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LINE,
    STUFF,
    WATER,
    WET,
    bottle,
    car,
    card,
    cooler,
    figure,
    glass,
    grain,
    ground,
    hand,
    machine,
    math,
    mix,
    np,
    page,
    person,
    rect,
    ring,
    rule,
    sheet,
    spread,
    tint,
    way,
    words,
)

COLOURS = "real"


@figure("e2-13-opening-not-detected", size=(FULL, 3.0), kind="drawing",
        alt="A bottle of clear water, and beside it a sheet of paper with the head: report on one bottle, well in the yard. Its lines are nitrate 8 mg/L, chloride 21 mg/L, lead 0.6 micrograms per litre, and PFOA: not detected. A red ring is drawn around the last line, with a question mark beside it.")
def opening(c):
    page(c, FULL, 3.0)
    ground(c, 0.4, 13.0, 0.5, "#A8A29E")
    bottle(c, 2.3, 0.5, 1.7, 3.1, 0.93)
    card(c, 1.6, 1.3, 3.0, 2.4)
    words(c, 2.3, 2.08, "well,", size=FINE)
    words(c, 2.3, 1.65, "one bottle", size=FINE)
    sheet(c, 5.0, 0.85, 11.9, 7.2)
    words(c, 5.5, 6.65, r"\textbf{Report}", pos="right", size="large")
    words(c, 5.5, 6.1, "water of the well, one bottle", GREY, pos="right", size=FINE)
    rule(c, 5.5, 11.4, 5.72)
    for k, (what, much) in enumerate((("nitrate", "8 mg/L"), ("chloride", "21 mg/L"), ("lead", "0.6 µg/L"), ("PFOA", "not detected"))):
        y = 5.2 - 0.92 * k
        words(c, 5.6, y, what, pos="right", size="large")
        words(c, 11.2, y, much, pos="left", size="large")
        if k < 3:
            rule(c, 5.5, 11.4, y - 0.46, mix("#6B7280", 0.6))
    ring(c, 5.25, 1.98, 11.62, 2.9)
    words(c, 12.45, 2.45, r"\textbf{?}", "#DC2626", size="Huge")


@figure("e2-13-way-of-a-bottle", size=(FULL, 3.3), kind="drawing",
        alt="Five stops in a row: the river, the hand, the box, the bench and the screen, joined by arrows. Above each stop stands what can get in: dust and exhaust at the river, talc and skin at the hand, the wall of the bottle and days of waiting in the box, reagents and air at the bench, and noise at the screen. A bracket over the first four says dirt, and only the last stop is the instrument.")
def way_bottle(c):
    page(c, FULL, 3.3)
    xs = (1.35, 4.05, 6.75, 9.4, 12.05)
    ground(c, 0.2, 13.26, 1.25, "#A8A29E")
    for x, name in zip(xs, ("river", "hand", "box", "bench", "screen"), strict=True):
        words(c, x, 0.55, rf"\textbf{{{name}}}")
    rect(c, 0.2, 1.03, 2.5, 1.5, WET, None, layer=FILL)
    c.path([(0.2 + 2.3 * t / 40, 1.5 + 0.05 * math.sin(t * 0.9)) for t in range(41)], color=WATER, width=1.3)
    car(c, 1.35, 2.35, 1.3)
    c.path([(0.55, 2.35), (2.15, 2.35)], color=INK, width=2.0)
    for x in (0.75, 1.95):
        c.segment((x, 1.45), (x, 2.35), color=INK, width=1.6)
    bottle(c, 3.75, 1.55, 0.62, 1.0, 0.8, cap=False)
    hand(c, 3.92, 2.0, 1.0)
    cooler(c, 6.75, 1.25)
    rect(c, 8.55, 1.25, 10.25, 1.4, "#D6D3D1", INK, 0.9, layer=FILL)
    glass(c, 9.0, 1.4, 0.55, 0.8)
    glass(c, 9.75, 1.4, 0.55, 0.8, 0.45)
    machine(c, 12.05, 1.25)
    for a, b in ((2.55, 3.2), (5.35, 5.75), (7.75, 8.35), (10.4, 11.05)):
        way(c, (a, 1.85), (b, 1.85), colour=GREY, width=2.0)
    got = (("dust from", "the road,", "the bridge"), ("talc, skin,", "breath"), ("the wall of", "the bottle,", "days"), ("reagents,", "air of", "the room"), ("the noise", "of the", "instrument"))
    for k, (x, said) in enumerate(zip(xs, got, strict=True)):
        color = DIRT if k < 4 else COMPUTED
        for j, t in enumerate(said):
            words(c, x, 6.0 - 0.45 * j, t, color)
        way(c, (x, 4.65), (x, 3.55 if k != 4 else 2.95), colour=color, width=2.4 if k < 4 else 1.4)
        if k < 4:
            for j, (u, v) in enumerate(spread(6, x - 0.7, 3.5, x + 0.7, 4.7, seed=k + 3, far=0.25)):
                if abs(u - x) > 0.2:
                    grain(c, u, v, 0.055, DIRT, j)
    c.path([(0.4, 6.4), (0.4, 6.6), (10.6, 6.6), (10.6, 6.4)], color=DIRT, width=1.2)
    words(c, 5.5, 7.05, r"\textbf{dirt that gets in before the instrument}", DIRT)
    c.path([(11.2, 6.4), (11.2, 6.6), (12.95, 6.6), (12.95, 6.4)], color=COMPUTED, width=1.2)
    words(c, 12.05, 7.05, r"\textbf{instrument}", COMPUTED)


@figure("e2-13-patterson-room", size=(FULL, 3.2), kind="drawing",
        alt="Two rooms side by side, each with a tin and a bowl with a piece of the same fresh fish. In the left room red dots of lead fill the air and lie on the table and on the fish: the tin and the fresh fish show the same amount of dots. In the right room a hood blows clean air over the table. The fish has one dot, the tin has many.")
def patterson(c):
    page(c, FULL, 3.2)
    for k, (x0, name) in enumerate(((0.3, "a usual laboratory"), (6.95, "a clean laboratory"))):
        x1 = x0 + 6.2
        rect(c, x0, 1.0, x1, 6.75, "#F5F1EB" if k == 0 else "#F3F9FC", INK, 1.3, layer=BACK)
        words(c, (x0 + x1) / 2, 7.3, rf"\textbf{{{name}}}")
        rect(c, x0 + 0.5, 1.75, x1 - 0.5, 1.95, "#D6D3D1", INK, 0.9, layer=FILL)
        for x in (x0 + 0.8, x1 - 0.8):
            c.segment((x, 1.0), (x, 1.75), color=INK, width=2.0)
        tin, bowl = x0 + 1.7, x0 + 4.4
        rect(c, tin - 0.6, 1.95, tin + 0.6, 2.95, "#CBD5E1", INK, 1.1, layer=FILL)
        for y in (2.2, 2.7):
            rule(c, tin - 0.6, tin + 0.6, y, INK, 0.6)
        c.polygon([(bowl - 0.55, 1.95), (bowl + 0.55, 1.95), (bowl + 1.05, 2.55), (bowl - 1.05, 2.55)], fill="white", color=INK, width=1.1, layer=FILL)
        fish(c, bowl - 0.12, 2.8, 0.55, "#64748B")
        words(c, tin, 0.55, "from the tin")
        words(c, bowl, 0.55, "fresh")
        rng = np.random.default_rng(5)
        many = [(tin + u, 2.4 + v) for u, v in rng.uniform((-0.48, -0.35), (0.48, 0.42), (14, 2))]
        for p in many:
            c.point(p, color=STUFF, r=1.9)
        if k == 0:
            for p in spread(60, x0 + 0.25, 3.4, x1 - 0.25, 6.5, seed=2, far=0.4):
                c.point(tuple(p), color=STUFF, r=1.5)
            for u, v in rng.uniform((-0.75, -0.1), (0.6, 0.15), (14, 2)):
                c.point((bowl + u, 2.8 + v), color=STUFF, r=1.9)
        else:
            rect(c, x0 + 0.6, 5.6, x1 - 0.6, 6.35, "#E5E7EB", INK, 1.1, layer=FILL)
            words(c, (x0 + x1) / 2, 5.97, "air through a filter", size=FINE)
            for j in range(6):
                x = x0 + 0.95 + 0.86 * j
                way(c, (x, 5.45), (x, 3.75), colour=AIR, width=1.4, head=0.2)
            c.point((bowl + 0.05, 2.78), color=STUFF, r=2.2)


@figure("e2-13-three-blanks", size=(FULL, 3.0), kind="drawing",
        alt="A road with four stops: bottle and box, river bank, the way back, and bench with instrument. Three bars show how far each blank has gone. The bench blank has only the last stop. The trip blank has the box, the river closed, the way back and the bench. The field blank has all of them and is opened at the river.")
def three_blanks(c):
    page(c, FULL, 3.0)
    x0, w = 3.2, 2.42
    xs = [x0 + w * (k + 0.5) for k in range(4)]
    for x, name in zip(xs, (("bottle", "and box"), ("river", "bank"), ("the way", "back"), ("bench and", "instrument")), strict=True):
        words(c, x, 7.2, rf"\textbf{{{name[0]}}}")
        words(c, x, 6.72, rf"\textbf{{{name[1]}}}")
    for k in range(5):
        c.segment((x0 + w * k, 0.35), (x0 + w * k, 7.4), color=mix("#6B7280", 0.6), width=0.6, layer=BACK)
    rule(c, 0.3, 12.9, 6.3, GREY, 0.8)
    for r, (name, said, stops, color) in enumerate((("bench blank", "clean water", (3,), COMPUTED), ("trip blank", "never opened", (0, 1, 2, 3), "#6D28D9"),
                                                    ("field blank", "opened at the river", (0, 1, 2, 3), LINE))):
        y = 5.2 - 1.85 * r
        words(c, 0.3, y + 0.25, rf"\textbf{{{name}}}", color, pos="right")
        words(c, 0.3, y - 0.25, said, pos="right", size=FINE)
        c.rounded_rect(x0 + w * stops[0] + 0.15, y - 0.55, x0 + w * 4 - 0.15, y + 0.55, 0.2, fill=tint(color, 0.8), color=color, width=1.2, layer=FILL)
        for s in stops:
            x = xs[s]
            closed = not (r == 2 and s == 1) and s != 3
            bottle(c, x - (0.35 if not closed and s == 1 else 0), y - 0.42, 0.42, 0.52, 0.85, cap=closed)
            if r == 2 and s == 1:
                for j, (u, v) in enumerate(((0.1, 0.35), (0.3, 0.05), (0.55, 0.28), (0.5, -0.2), (0.85, 0.05), (0.75, 0.38))):
                    grain(c, x + u, y + v, 0.055, DIRT, j)
            elif r == 1 and s == 1:
                words(c, x + 0.35, y, "closed", color, pos="right", size=FINE)


TRIPS = (("A", ("<0.1", "<0.1", "0.4"), "1.3"), ("B", ("<0.1", "0.6", "0.6"), "1.5"), ("C", ("0.5", "0.5", "0.5"), "0.7"), ("D", ("<0.1", "<0.1", "<0.1"), "0.9"))


@figure("e2-13-check-blank", size=(FULL, 2.4), kind="drawing",
        alt="A table of zinc in micrograms per litre. Trip A: bench blank and trip blank below 0.1, field blank 0.4, sample 1.3. Trip B: bench blank below 0.1, trip blank 0.6, field blank 0.6, sample 1.5. Trip C: all three blanks 0.5, sample 0.7. Trip D: all three blanks below 0.1, sample 0.9.")
def check_blank(c):
    page(c, FULL, 2.4)
    xs = (1.2, 3.9, 6.4, 8.9, 11.8)
    rect(c, 10.4, 0.25, 13.1, 5.75, tint(WATER, 0.88), None, layer=BACK)
    for x, name in zip(xs, ("trip", "bench blank", "trip blank", "field blank", "sample"), strict=True):
        words(c, x, 5.3, rf"\textbf{{{name}}}", GREY)
    words(c, 7.65, 0.55, "zinc, µg/L", GREY, size=FINE)
    rule(c, 0.4, 13.0, 4.9, GREY, 0.8)
    for r, (name, blanks, sample) in enumerate(TRIPS):
        y = 4.4 - 0.95 * r
        words(c, xs[0], y, rf"\textbf{{{name}}}")
        for x, v in zip(xs[1:4], blanks, strict=True):
            dirty = "<" not in v
            if dirty:
                c.rounded_rect(x - 0.62, y - 0.32, x + 0.62, y + 0.32, 0.12, fill=tint(DIRT, 0.72), color=DIRT, width=0.9, layer=FILL)
            words(c, x, y, v.replace("<", "$<$"))
        words(c, xs[4], y, rf"\textbf{{{sample}}}", WATER)
        if r < 3:
            rule(c, 0.4, 13.0, y - 0.48, mix("#6B7280", 0.6))


# ------------------------------------------------------------------------------------------------ from the hill to the vial
@figure("e2-13-one-gram-of-a-hill", size=(FULL, 2.9), kind="drawing",
        alt="Four pictures from left to right with arrows: a hill of 5000 tonnes with a small person beside it, a bag of 1 kilogram, a spoon, and a vial with 1 gram. Dark flecks lie here and there in the hill and are seldom in the smaller amounts.")
def one_gram(c):
    page(c, FULL, 2.9)
    ground(c, 0.2, 13.26, 1.3, "#A8A29E")
    t = np.linspace(0, 1, 60)
    top = [(0.4 + 5.2 * v, 1.3 + 4.3 * math.sin(math.pi * v) ** 1.25 + 0.07 * math.sin(31 * v) * math.sin(math.pi * v)) for v in t]
    c.polygon(top, fill=mix("#92400E", 0.62), color="#92400E", width=1.2, layer=FILL)
    for j, (u, v) in enumerate(spread(26, 0.9, 1.45, 5.1, 5.2, seed=8, far=0.5)):
        if v < 1.15 + 4.3 * math.sin(math.pi * (u - 0.4) / 5.2) ** 1.25:
            grain(c, u, v, 0.075, STUFF, j)
    person(c, 5.75, 1.3, 0.42)
    c.polygon([(6.95, 1.3), (8.35, 1.3), (8.5, 2.6), (8.15, 3.1), (7.2, 3.1), (6.8, 2.6)], fill="#E7D3BE", color=INK, width=1.1, layer=FILL)
    c.segment((7.2, 3.1), (8.15, 3.1), color=INK, width=2.6)
    grain(c, 7.5, 2.0, 0.07, STUFF, 3)
    grain(c, 8.0, 2.5, 0.07, STUFF, 5)
    spoon(c, 10.1, 1.75, 0.85)
    grain(c, 10.0, 1.92, 0.07, STUFF, 2)
    rect(c, 12.15, 1.3, 12.65, 2.15, "white", INK, 1.1, layer=FILL)
    rect(c, 12.18, 1.33, 12.62, 1.6, "#C79A6B", None, layer=FILL)
    c.rounded_rect(12.1, 2.15, 12.7, 2.38, 0.05, fill="#6B7280", color=INK, width=0.8, layer=FILL)
    for a, b in ((5.95, 6.7), (8.65, 9.2), (11.15, 11.9)):
        way(c, (a, 2.5), (b, 2.5), colour=GREY, width=2.0)
    for x, big, small in ((3.0, "the hill", "5000 t"), (7.65, "the bag", "1 kg"), (10.15, "the spoon", "some grams"), (12.4, "the vial", "1 g")):
        words(c, x, 0.72, rf"\textbf{{{big}}}")
        words(c, x, 0.25, small, GREY)
    words(c, 9.7, 5.6, "one gram speaks for", LINE)
    words(c, 9.7, 5.12, "five thousand million grams", LINE)


def spoon(c, x, y, s=1.0, fill="#C79A6B"):
    """A spoon with a heap of soil, its bowl at (x, y)."""
    a = np.linspace(math.pi, 2 * math.pi, 30)
    c.polygon([(x + 0.75 * s * math.cos(v), y + 0.42 * s * math.sin(v)) for v in a], fill="#D1D5DB", color=INK, width=1.0, layer=FILL)
    b = np.linspace(0, math.pi, 30)
    c.polygon([(x + 0.68 * s * math.cos(v), y + 0.36 * s * math.sin(v)) for v in b], fill=fill, color="#92400E", width=0.8, layer=FILL)
    c.segment((x + 0.72 * s, y), (x + 1.35 * s, y + 0.28 * s), color=INK, width=2.4)


@figure("e2-13-grains-in-a-spoon", size=(FULL, 2.5), kind="graph",
        alt="Six round spoonfuls of soil grains, drawn by a computer with one dark flake per spoon on average. They have FLAKES flakes.".replace("FLAKES", "3, 0, 2, 2, 1 and 1"))
def grains(c):
    page(c, FULL, 2.5)
    rng = np.random.default_rng(13)
    count = [int(v) for v in rng.poisson(1.0, 6)]
    assert count == FLAKES, count
    for k, n in enumerate(count):
        x, y, r = 1.35 + 2.15 * k, 3.65, 0.95
        c.circle((x, y), r, fill="#F1E3D3", color=INK, width=1.3, layer=FILL)
        for j, (u, v) in enumerate(spread(60, -r, -r, r, r, seed=30 + k, far=0.17)):
            if math.hypot(u, v) < r - 0.1:
                grain(c, x + u, y + v, 0.075, "#D2AE86", j)
        put = [p for p in spread(12, -0.6, -0.6, 0.6, 0.6, seed=60 + k, far=0.45) if math.hypot(*p) < 0.72][:n]
        for j, (u, v) in enumerate(put):
            grain(c, x + u, y + v, 0.13, STUFF, j + 3)
        words(c, x, 1.95, f"spoon {k + 1}")
    words(c, 6.73, 5.55, "one flake in a spoon on average", GREY)
    words(c, 6.73, 0.9, "What does each report say?", LINE)


FLAKES = [3, 0, 2, 2, 1, 1]


@figure("e2-13-check-samples", size=(FULL, 3.5), kind="drawing",
        alt="Four panels. A: a river over a year with high water three times; the samples lie on dry summer days between them. B: a pond that is dark at the east end, with three bottles all at the west end. C: a field in two halves, each with the same grid of nine samples. D: a row of 36 days, with a sample on each sixth day; two dark days lie between the samples.")
def check_samples(c):
    page(c, FULL, 3.5)
    asked = (("A", "How much zinc went down", "the river in the year?"), ("B", "What is the mean", "of the pond?"), ("C", "Is the left half", "worse than the right?"), ("D", "Was the limit broken", "on any day?"))
    for k, (name, one, two) in enumerate(asked):
        x0, y0 = 0.3 + 6.6 * (k % 2), 4.65 if k < 2 else 0.25
        rect(c, x0, y0, x0 + 6.25, y0 + 4.0, "white", mix("#6B7280", 0.35), 0.9, layer=BACK)
        words(c, x0 + 0.25, y0 + 3.6, rf"\textbf{{{name}}}", LINE, pos="right")
        words(c, x0 + 0.8, y0 + 3.6, one, pos="right")
        words(c, x0 + 0.8, y0 + 3.15, two, pos="right")
        if k == 0:
            t = np.linspace(0, 1, 160)
            flood = 0.25 + sum(a * np.exp(-((t - m) / 0.025) ** 2) for a, m in ((1.6, 0.12), (1.2, 0.27), (1.75, 0.88))) + 0.12 * np.cos(2 * np.pi * t)
            line = [(x0 + 0.35 + 5.5 * u, y0 + 0.65 + v) for u, v in zip(t, flood, strict=True)]
            c.polygon([*line, (x0 + 5.85, y0 + 0.65), (x0 + 0.35, y0 + 0.65)], fill=WET, color=None, layer=FILL)
            c.path(line, color=WATER, width=1.4)
            for u in (0.42, 0.48, 0.54, 0.60, 0.66):
                c.point((x0 + 0.35 + 5.5 * u, y0 + 0.65 + np.interp(u, t, flood)), color=INK, r=3)
            words(c, x0 + 0.35, y0 + 0.32, "January", GREY, pos="right", size=FINE)
            words(c, x0 + 5.85, y0 + 0.32, "December", GREY, pos="left", size=FINE)
        elif k == 1:
            for j in range(24):
                a = x0 + 0.5 + 5.2 * j / 24
                rect(c, a, y0 + 0.5, a + 5.2 / 24 + 0.01, y0 + 2.7, mix("#BE123C", 0.92 - 0.72 / (1 + math.exp(-(j - 15) / 2.2))), None, layer=FILL)
            rect(c, x0 + 0.5, y0 + 0.5, x0 + 5.7, y0 + 2.7, None, WATER, 1.3)
            for u, v in ((0.85, 2.2), (1.35, 1.5), (0.95, 0.9)):
                c.point((x0 + u, y0 + v), color=INK, r=3)
        elif k == 2:
            for side in (0, 1):
                a = x0 + 0.5 + 2.65 * side
                rect(c, a, y0 + 0.4, a + 2.55, y0 + 2.7, tint("#65A30D", 0.82 if side else 0.7), "#4D7C0F", 1.0, layer=FILL)
                for i in range(3):
                    for j in range(3):
                        c.point((a + 0.45 + 0.82 * i, y0 + 0.75 + 0.8 * j), color=INK, r=3)
        else:
            for j in range(36):
                a = x0 + 0.35 + 5.55 * j / 36
                bad = j in (8, 27)
                rect(c, a, y0 + 1.1, a + 0.125, y0 + (2.45 if bad else 1.5 + 0.12 * math.sin(j * 1.3)), STUFF if bad else mix("#6B7280", 0.6), None, layer=FILL)
                if j % 6 == 0:
                    c.point((a + 0.06, y0 + 0.8), color=INK, r=3)
            rule(c, x0 + 0.3, x0 + 5.95, y0 + 2.05, LINE, 1.1, "dashed")
            words(c, x0 + 5.95, y0 + 2.35, "limit", LINE, pos="left", size=FINE)
            words(c, x0 + 3.1, y0 + 0.36, "36 days", GREY, size=FINE)
