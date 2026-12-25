"""A3, Chapter 12: the lab with the coloured rinse, a wrong idea, and the figures of two problems."""

from _a3_12 import (
    ANALYTE,
    DISTURB,
    DYE,
    FINE,
    FULL,
    GREY,
    INK,
    RIGHT,
    WATER,
    Plot,
    bottle,
    cup,
    figure,
    math,
    model,
    np,
    page,
    rect,
    tint,
    words,
)

ONE = 0.045                               # one drop in a litre takes 4.5 percent of the light


def signal(drops):
    """The light that is missing, in percent."""
    return 100 * (1 - (1 - ONE) ** drops)


def pink(drops):
    """The colour of the water, with a trace of blue when it has no colour that one can see."""
    return tint(DYE, 1 - 0.75 * min(1.0, signal(drops) / 60)) if drops > 0.5 else tint(WATER, 0.93)


def surface(c, x, y, level):
    """The line of the water in a cup of 1.3 by 1.75."""
    half = 0.52 + 0.13 * level
    c.segment((x - half, y + 1.75 * level), (x + half, y + 1.75 * level), color=GREY, width=0.7)


assert [round(signal(n), 1) for n in (0, 1, 2, 4, 8)] == [0, 4.5, 8.8, 16.8, 30.8]


@figure("a3-12-lab-two-rows-of-cups", size=(FULL, 3.4), kind="drawing",
        alt="Above: cup A with a pink film gets 150 millilitres of water once. Cup B with the same film gets 50 millilitres three times, and the water is nearly without colour after the second time. Below: a row of five cups with the labels 0, 1, 2, 4 and 8 from colourless to pink, on a tray before white paper.")
def cups(c):
    page(c, FULL, 3.4)
    for y, name, vol, seq in ((6.35, "A", 150, (2.6,)), (3.75, "B", 50, (7.8, 0.15, 0.003))):
        cup(c, 1.2, y, 1.3, 1.75, label=name, film=tint(DYE, 0.25))
        for k, s in enumerate(seq):
            x = 4.6 + 3.6 * k
            c.arrow((x - 2.5, y + 0.85), (x - 0.9, y + 0.85), color=INK, width=1.1)
            words(c, x - 1.72, y + 1.15, f"{vol} mL", size=FINE)
            cup(c, x, y, 1.3, 1.75, pink(s), 0.82 if vol == 150 else 0.4, name)
            surface(c, x, y, 0.82 if vol == 150 else 0.4)
    words(c, 5.9, 7.35, "one large rinse", pos="right")
    words(c, 12.85, 5.85, "three small rinses", pos="left")
    # the row of known cups
    rect(c, 0.5, 0.95, 12.96, 3.15, "white", GREY, 0.7)
    rect(c, 0.3, 0.72, 13.16, 0.95, "#E5E7EB", GREY, 0.7)
    for k, n in enumerate((0, 1, 2, 4, 8)):
        cup(c, 2.0 + 2.36 * k, 0.95, 1.3, 1.75, pink(n), 0.4, str(n))
        surface(c, 2.0 + 2.36 * k, 0.95, 0.4)
    words(c, 6.73, 0.35, "drops in a litre: the row stands in each picture")


@figure("a3-12-lab-line-of-known-cups", size=(FULL, 2.08), kind="drawing",
        alt="A table with six columns. The first one has the known cups 0, 1, 2, 4 and 8 drops in a litre. The next ones, for the value in the picture, the share of light and the signal, are empty. The two columns on the right are computed: share of light 1, 0.955, 0.912, 0.832 and 0.692, and signal 0, 4.5, 8.8, 16.8 and 30.8 percent.")
def sheet(c):
    page(c, FULL, 2.08)
    xs = (0.2, 2.3, 4.6, 6.7, 8.8, 11.0, 13.2)
    y0, dy = 0.25, 0.68
    top = y0 + 5 * dy
    rect(c, xs[4], y0, xs[6], top + 1.35, tint(GREY, 0.9))
    for k, name in enumerate((("drops in", "a litre"), ("value in", "the picture"), ("share", "of light"), ("signal,", "percent"), ("computed:", "share of light"), ("computed:", "signal, percent"))):
        x = (xs[k] + xs[k + 1]) / 2
        for j, t in enumerate(name):
            words(c, x, top + 0.9 - 0.45 * j, t, "mutedtext" if k > 3 else INK, size=FINE)
    for j, n in enumerate((0, 1, 2, 4, 8)):
        y = top - (j + 0.5) * dy
        words(c, (xs[0] + xs[1]) / 2, y, str(n))
        words(c, (xs[4] + xs[5]) / 2, y, f"{1 - signal(n) / 100:.3f}", "mutedtext")
        words(c, (xs[5] + xs[6]) / 2, y, f"{signal(n):.1f}", "mutedtext")
    for j in range(6):
        c.segment((xs[0], y0 + j * dy), (xs[-1], y0 + j * dy), color=GREY, width=0.6)
    c.segment((xs[0], top + 1.35), (xs[-1], top + 1.35), color=INK, width=1.0)
    for x in xs:
        c.segment((x, y0), (x, top + 1.35), color=GREY, width=0.6)


@figure("a3-12-lab-pink-steps", size=(FULL, 2.8), kind="graph",
        alt="An empty graph for the own points, with an axis in powers of ten from 0.001 to 100 drops in a litre. Faint computed steps stand in it: A 2.6, and B 7.8, 0.15 and 0.003. A broken line is at 0.8, the limit of a phone. A and the first rinse of B are above it, the other two are below it.")
def pinks(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.6, 1.2, 13.1, 6.1), (0, 4), (1e-3, 1e2), logy=True)
    p.axes((), (1e-3, 1e-2, 0.1, 1, 10, 100), "", "colour in the rinse water, drops in a litre", fy=lambda v: f"{v:g}", grid=True)
    r = 1.0
    row = (400 * r / (150 + r), *(400 * (r / (50 + r)) ** k for k in (1, 2, 3)))
    assert [float(f"{v:.2g}") for v in row] == [2.6, 7.8, 0.15, 0.003]
    for k, (name, v) in enumerate(zip((("A", "150 mL"), ("B, first", "50 mL"), ("B, second", "50 mL"), ("B, third", "50 mL")), row, strict=True)):
        a, b = p.at(k + 0.12, v), p.at(k + 0.88, v)
        c.segment(a, b, color=tint(DYE, 0.45), width=2.6)
        words(c, (a[0] + b[0]) / 2, a[1] + 0.28, f"computed {v:.2g}", "mutedtext", size=FINE)
        for j, t in enumerate(name):
            words(c, (a[0] + b[0]) / 2, 0.82 - 0.42 * j, t, size=FINE)
    p.level(0.8, color=INK, width=1.1)
    words(c, 13.05, p.v(0.8) + 0.28, "limit of a phone: 0.8", pos="left", size=FINE)


@figure("a3-12-misconception-machine-repairs", size=(FULL, 2.6), kind="graph",
        alt="Two bell curves over the axis of the result in percent of the true value, both with the middle at 90. The one of the cheap instrument is wide and low, the one of the dear instrument is narrow and high. A broken line at 100 marks the true value. Under the narrow curve nothing of it is reached.")
def repairs(c):
    page(c, FULL, 2.6)
    model(c, 13.2, 6.3)
    p = Plot(c, (0.9, 1.2, 13.1, 5.7), (70, 112), (0, 1.08))
    p.axes(range(70, 111, 10), (), "result, percent of the true value", "")
    x = np.linspace(70, 112, 400)
    for s, h, color, name, at in ((5.0, 0.3, DISTURB, "cheap instrument", (81.5, 0.4)), (1.0, 1.0, ANALYTE, "dear instrument", (91.6, 0.93))):
        y = h * np.exp(-(((x - 90) / s) ** 2) / 2)
        c.polygon([p.at(70, 0), *[p.at(a, b) for a, b in zip(x, y, strict=True)], p.at(112, 0)], fill=tint(color, 0.85), color=None)
        p.points(x, y, color, 1.5)
        words(c, *p.at(*at), name, color, pos="right" if s < 2 else "left")
    p.upright(100, color=INK, width=1.2)
    words(c, p.u(100) + 0.15, p.v(0.72), "true value", pos="right")
    c.arrow(p.at(99.7, 0.5), p.at(91.6, 0.5), color=GREY, width=1.2)
    words(c, p.u(95.7), p.v(0.57), "lost on the way", size=FINE)


@figure("a3-12-problem-lake-bottle", size=(FULL, 3.3), kind="drawing",
        alt="Six numbered pictures. 1: a bottle is held into a lake with bare hands. 2: its cap lies on the ground. 3: the bottle stands in a warm car for two days. 4: the water runs through a filter. 5: a vial stands open. 6: the instrument, and beside it a second bottle with pure water that is opened only here.")
def lake(c):
    page(c, FULL, 3.3)
    w, h = 4.25, 3.75
    brown = "#6B4F2A"
    green = tint("#4D7C5F", 0.55)
    at = lambda k: (0.25 + (k % 3) * (w + 0.12), 4.35 - (k // 3) * (h + 0.35))
    for k, t in enumerate(("in the lake, bare hands", "the cap on the ground", "two days in a warm car", "through a filter", "open on the table", "at the instrument")):
        x, y = at(k)
        c.rounded_rect(x, y, x + w, y + h, 0.12, color=GREY, width=0.7, fill="white")
        words(c, x + 0.35, y + h - 0.35, str(k + 1), "mutedtext")
        words(c, x + w / 2, y + 0.32, t, size=FINE)
    # 1
    x, y = at(0)
    s = np.linspace(0, 1, 60)
    c.polygon([(x + 0.05, y + 0.65), *[(x + 0.05 + (w - 0.1) * a, y + 1.75 + 0.06 * math.sin(26 * a)) for a in s], (x + w - 0.05, y + 0.65)], fill=tint(WATER, 0.75), color=None)
    bottle(c, x + 1.7, y + 1.0, 1.0, 1.9, green, 0.5, None)
    c.polygon([(x + 2.2, y + 2.1), (x + 2.75, y + 2.25), (x + 4.1, y + 3.1), (x + 4.1, y + 2.35), (x + 2.8, y + 1.75), (x + 2.2, y + 1.8)], fill="#F0D5B8", color=brown, width=0.9)
    # 2
    x, y = at(1)
    c.polygon([(x + 0.05, y + 0.65), (x + 0.05, y + 1.15), (x + w - 0.05, y + 1.15), (x + w - 0.05, y + 0.65)], fill="#D9C39A", color=None)
    for a in np.linspace(0.3, w - 0.3, 14):
        c.segment((x + a, y + 0.85 + 0.15 * math.sin(9 * a)), (x + a + 0.09, y + 0.85 + 0.15 * math.sin(9 * a)), color=brown, width=1.2)
    bottle(c, x + 1.4, y + 1.15, 1.0, 1.9, green, 0.62, None)
    rect(c, x + 2.7, y + 1.12, x + 3.3, y + 1.4, "#374151")
    # 3
    x, y = at(2)
    c.path([(x + 0.45, y + 1.0), (x + 0.45, y + 1.75), (x + 1.05, y + 1.85), (x + 1.5, y + 2.75), (x + 3.0, y + 2.75), (x + 3.45, y + 1.85), (x + 3.85, y + 1.7), (x + 3.85, y + 1.0), (x + 0.45, y + 1.0)], color=INK, width=1.1)
    for u in (1.15, 3.15):
        c.circle((x + u, y + 1.0), 0.28, fill="#374151", color=INK, width=0.8)
    bottle(c, x + 2.2, y + 1.35, 0.6, 1.15, green)
    c.circle((x + 3.75, y + 3.2), 0.24, fill="#FBBF24", color="#B45309", width=0.8)
    # 4
    x, y = at(3)
    c.polygon([(x + 1.25, y + 3.0), (x + 2.95, y + 3.0), (x + 2.2, y + 1.95), (x + 2.0, y + 1.95)], fill="white", color=INK, width=1.0)
    c.polygon([(x + 1.52, y + 2.62), (x + 2.68, y + 2.62), (x + 2.2, y + 1.98), (x + 2.0, y + 1.98)], fill=green, color=None)
    bottle(c, x + 2.1, y + 0.75, 0.9, 1.15, green, 0.4, None)
    # 5
    x, y = at(4)
    c.segment((x + 0.3, y + 0.85), (x + w - 0.3, y + 0.85), color=brown, width=2.0)
    rect(c, x + 1.8, y + 0.88, x + 2.4, y + 1.5, green)
    c.path([(x + 1.8, y + 2.0), (x + 1.8, y + 0.88), (x + 2.4, y + 0.88), (x + 2.4, y + 2.0)], color=INK, width=1.1)
    rect(c, x + 2.95, y + 0.88, x + 3.5, y + 1.12, "#374151")
    for a, b in ((1.0, 2.9), (1.5, 2.6), (2.1, 3.0), (2.6, 2.5), (3.2, 2.9), (2.0, 2.35)):
        c.circle((x + a, y + b), 0.045, fill=GREY, color=GREY, width=0.4)
    # 6
    x, y = at(5)
    c.segment((x + 0.3, y + 0.85), (x + w - 0.3, y + 0.85), color=brown, width=2.0)
    c.rounded_rect(x + 0.4, y + 0.88, x + 2.3, y + 2.4, 0.1, color=INK, width=1.0, fill=tint(RIGHT, 0.75))
    rect(c, x + 0.65, y + 1.4, x + 2.05, y + 2.2, "white", INK, 0.6)
    c.path([(x + 0.65 + 1.4 * a, y + 1.47 + 0.6 * math.exp(-(((a - 0.5) / 0.09) ** 2))) for a in s], color=RIGHT, width=1.0)
    bottle(c, x + 3.2, y + 0.88, 0.8, 1.5, tint(WATER, 0.85))
    words(c, x + 3.2, y + 3.1, "pure water,", size=FINE)
    words(c, x + 3.2, y + 2.72, "opened here", size=FINE)


NORTH, SOUTH = (0.97, 0.80, 0.98), (0.85, 0.96, 0.99)


def chain(rs):
    out = [100.0]
    for r in rs:
        out.append(out[-1] * r)
    return out


assert [f"{v:.1f}" for v in chain(NORTH)] == ["100.0", "97.0", "77.6", "76.0"]
assert [f"{v:.1f}" for v in chain(SOUTH)] == ["100.0", "85.0", "81.6", "80.8"]


def labs(c, answer):
    p = Plot(c, (1.3, 1.25, 11.3, 6.1), (-0.15, 3.15), (60, 104))
    names = ("in the leaves", "in the water", "after cleaning", "in the vial")
    p.axes(range(4), (60, 70, 80, 90, 100), "", "caffeine that is left, percent", fx=lambda v: names[round(v)], grid=True)
    for rs, color, name, hollow in ((NORTH, ANALYTE, "North", False), (SOUTH, DISTURB, "South", True)):
        y = chain(rs)
        p.points(range(4), y, color, 1.4, "dashed" if hollow else "solid")
        p.dots(range(4), y, 2.6, color, hollow)
        words(c, p.u(3) + 0.4, p.v(y[3]) + (0.35 if hollow else -0.25), name, color, pos="right")
        if answer:
            places = ((0.55, 101.6), (1.98, 91.5), (2.5, 73.6)) if not hollow else ((0.3, 86.0), (1.36, 80.6), (2.5, 83.9))
            for r, at in zip(rs, places, strict=True):
                worst = r == min(rs)
                p.text(*at, f"$\\times {r:.2f}$" + (" (repair this)" if worst else ""), color)
        else:
            for k in range(1, 4):
                up = (k == 1) != hollow or (hollow and k > 1)
                p.text(k, y[k] + (2.6 if up else -2.6), f"{y[k]:.1f}", color)
    if not answer:
        p.text(0, 102.4, "100", INK)
    return p


@figure("a3-12-problem-two-labs", size=(FULL, 2.8), kind="graph",
        alt="The caffeine that is left after each step in two laboratories. North: 100, 97.0, 77.6 and 76.0 percent. South: 100, 85.0, 81.6 and 80.8 percent.")
def two(c):
    page(c, FULL, 2.8)
    model(c, 13.3, 6.75)
    labs(c, False)


@figure("a3-12-answer-two-labs", size=(FULL, 2.8), kind="graph",
        alt="The same two lines with the recovery of each step. North: 0.97, 0.80 and 0.98, and its second step, the cleaning, has to be repaired. South: 0.85, 0.96 and 0.99, and its first step, getting the caffeine out of the leaves, has to be repaired.")
def two_answer(c):
    page(c, FULL, 2.8)
    model(c, 13.3, 6.75)
    labs(c, True)
