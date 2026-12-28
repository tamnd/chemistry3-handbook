"""P9, Chapter 2: times on scales of powers of ten, the first moments, the way to count one photon, the sheet of the lab."""

from _p9_jab import FULL, GLOW, GREY, HEAT, INK, LIGHT, SPIN, bold, card, dot, figure, light, math, page, star, tint, words

COLOURS = "real"


@figure("p9-02-opening-a-clock-with-powers", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A clock face with fifteen marks, each one ten times later than the one before. The top is one femtosecond, and once round it is one second. Clockwise stand: the photon is taken at 1 femtosecond, the molecule falls to its lowest excited state before 10 picoseconds, the green protein glows at 2.6 nanoseconds, a complex of ruthenium glows at 650 nanoseconds, you blink after some tenths of a second.")
def clock(c):
    """P9, Chapter 2, fig:jab-opening. One turn is fifteen powers of ten, 24 degrees for each."""
    page(c, FULL, 3.5)
    o, r = (6.73, 4.35), 2.75

    def at(lg, k):
        a = math.radians(90 - 24 * (lg + 15))
        return o[0] + k * math.cos(a), o[1] + k * math.sin(a)

    c.circle(o, r, color=INK, width=2.0, fill="#F8FAFC")
    names = {-12: "1 ps", -9: "1 ns", -6: "1 \\textmu s", -3: "1 ms"}
    for lg in range(-15, 0):
        big = lg % 3 == 0
        c.segment(at(lg, r - (0.3 if big else 0.16)), at(lg, r), color=INK, width=1.8 if big else 0.9)
        if lg in names:
            words(c, *at(lg, r - 0.72), names[lg])
    words(c, o[0], o[1] + 2.15, "1 fs")
    words(c, o[0], o[1] + 1.65, "(and 1 s)", color=GREY)
    c.path([at(-15 + 7.3 * k / 60, 1.15) for k in range(61)], color=GREY, width=1.2)
    c.arrow(at(-7.75, 1.15), at(-7.45, 1.13), color=GREY, width=1.2)
    c.arrow(o, at(-15, 1.0), color=INK, width=2.2)
    dot(c, *o, r=0.12)
    for lg, hue, x, y, two, side in ((-15, LIGHT, 8.6, 8.35, ("the photon is taken",), "right"), (-11.05, HEAT, 10.0, 3.7, ("the heat of the blow", "has gone out"), "right"), (-8.585, GLOW, 9.3, 1.3, ("the green protein", "glows"), "right"),
                                     (-6.19, SPIN, 3.9, 1.3, ("a complex of", "ruthenium glows"), "left"), (-0.7, GREY, 4.4, 8.1, ("you blink",), "left")):
        p = at(lg, r)
        dot(c, *p, color=hue, r=0.15)
        s = 1 if side == "right" else -1
        c.segment(at(lg, r + 0.2), (x - 0.12 * s, y), color="muted", width=0.8)
        for k, t in enumerate(two):
            words(c, x, y - 0.5 * k, t, pos=side, color=hue)


@figure("p9-02-nuclei-stand-still", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three fields with two atoms and a cloud. Before: a narrow cloud between the atoms. One femtosecond after: the cloud is wide and has a new shape, and the atoms stand on the same two dashed lines. Some hundred femtoseconds after: the atoms have moved apart from the dashed lines, and arrows show their swing.")
def nuclei(c):
    """P9, Chapter 2, fig:jab-nuclei."""
    page(c, FULL, 2.6)

    def cloud(m, y, a, b, hue):
        c.polygon([(m + a * math.cos(math.radians(k)), y + b * math.sin(math.radians(k))) for k in range(0, 360, 6)], fill=tint(hue, 0.8), color=hue, width=1.0)

    for n, (head, text) in enumerate((("before", ("cloud and atoms", "fit together")), ("1 fs after", ("a new cloud,", "the atoms stand still")), ("some 100 fs after", ("the atoms swing", "in the new cloud")))):
        x = 0.1 + 4.45 * n
        m = x + 2.15
        card(c, x, 0.1, x + 4.3, 6.5)
        words(c, m, 6.05, bold(head))
        if n == 0:
            cloud(m, 3.7, 1.15, 0.62, GREY)
        else:
            cloud(m, 3.7, 1.75, 1.15, LIGHT)
        d = 0.62 if n < 2 else 1.0
        for s in (-1, 1):
            c.segment((m + 0.62 * s, 1.95), (m + 0.62 * s, 5.45), color="muted", width=0.8, dash="dashed")
            c.circle((m + d * s, 3.7), 0.27, fill=tint(INK, 0.45), color=INK, width=1.0)
            if n == 2:
                c.arrow((m + 0.35 * s, 3.0), (m + 1.25 * s, 3.0), color=INK, width=1.3)
        for j, s in enumerate(text):
            words(c, m, 1.35 - 0.5 * j, s)


@figure("p9-02-check-what-has-moved", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A table with empty fields. The columns are the times 1 femtosecond, 100 femtoseconds and 100 picoseconds. The rows ask: has the cloud changed, have the atoms moved, is the liquid warmer.")
def empty(c):
    """P9, Chapter 2, fig:jab-check-moved."""
    page(c, FULL, 2.2)
    for k, s in enumerate(("1 fs", "100 fs", "100 ps")):
        words(c, 6.6 + 2.6 * k, 5.1, bold(s))
    for j, s in enumerate(("Has the cloud changed?", "Have the atoms moved?", "Is the liquid warmer?")):
        y = 4.0 - 1.4 * j
        words(c, 0.3, y, s, pos="right")
        for k in range(3):
            card(c, 5.5 + 2.6 * k, y - 0.5, 7.7 + 2.6 * k, y + 0.5)


def scale(c, x0, x1, a, b, y, names):
    """A line of powers of ten from 10**a to 10**b with names below. Gives the place of a logarithm."""
    def at(lg):
        return x0 + (x1 - x0) * (lg - a) / (b - a)

    c.segment((x0, y), (x1, y), color=INK, width=1.3)
    for lg in range(math.ceil(a), math.floor(b) + 1):
        big = lg in names
        c.segment((at(lg), y - (0.16 if big else 0.08)), (at(lg), y), color=INK, width=1.1 if big else 0.7)
        if big:
            words(c, at(lg), y - 0.45, names[lg])
    return at


NAMES = {-15: "1 fs", -12: "1 ps", -9: "1 ns", -6: "1 \\textmu s", -3: "1 ms", 0: "1 s"}


@figure("p9-02-fifteen-powers", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="A line of time from one femtosecond to some seconds in powers of ten. Grey and orange dots on the left are steps without light: 40 femtoseconds for the spin of the ruthenium complex, 180 femtoseconds for beta-carotene from S2 to S1, and 5, 6 and 9 picoseconds for cooling and for beta-carotene from S1 to S0. After an empty gap come glows: 2.6 nanoseconds for EGFP, 19.2 for quinine, 650 for the ruthenium complex, and 2 seconds for an afterglow.")
def fifteen(c):
    """P9, Chapter 2, fig:jab-fifteen. The sources stand in the text."""
    page(c, FULL, 3.4)
    y = 2.0
    at = scale(c, 0.35, 13.1, -15.3, 0.6, y, NAMES)
    c.segment((at(-15), y), (at(-15), y + 1.0), color=LIGHT, width=1.6)
    words(c, 0.2, y + 1.75, "one swing", pos="right", color=LIGHT)
    words(c, 0.2, y + 1.25, "of light", pos="right", color=LIGHT)
    for t, hue, h, lines in ((40e-15, SPIN, 5.1, ("40 fs: ruthenium", "complex turns a spin")), (180e-15, HEAT, 3.7, ("180 fs: $\\beta$-carotene,", "S$_2$ to S$_1$")), (5e-12, HEAT, 0, ()), (6e-12, HEAT, 2.0, ("5, 6, 9 ps:", "cooling, and", "S$_1$ to S$_0$")),
                             (9e-12, HEAT, 0, ()), (2.6e-9, GLOW, 5.1, ("2.6 ns:", "EGFP")), (19.2e-9, GLOW, 3.4, ("19.2 ns:", "quinine")), (650e-9, SPIN, 2.0, ("650 ns: red light of", "the ruthenium complex")), (2.0, SPIN, 4.6, ("2 s: an afterglow", "from T$_1$"))):
        x = at(math.log10(t))
        dot(c, x, y, color=hue, r=0.11)
        if not h:
            continue
        c.segment((x, y + 0.14), (x, y + h - 0.3 - 0.0), color="muted", width=0.7)
        for k, s in enumerate(lines):
            words(c, x + (0.12 if t > 1 else -0.08), y + h - 0.0 + 0.5 * (len(lines) - 1 - k), s, pos="left" if t > 1 else "right", color=hue)
    for a, b, s, hue in ((-14.6, -10.9, "without light", HEAT), (-8.8, 0.45, "light", GLOW)):
        c.segment((at(a), 0.85), (at(b), 0.85), color=hue, width=3.0)
        words(c, (at(a) + at(b)) / 2, 0.42, s, color=hue)


@figure("p9-02-check-order-of-events", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Five cards in no order: light comes out, the cloud takes its new shape, the liquid takes up the first heat, S2 becomes S1, you blink. Below them stands an empty line of time from one femtosecond to one second in powers of ten.")
def order(c):
    """P9, Chapter 2, fig:jab-check-order."""
    page(c, FULL, 2.4)
    for k, two in enumerate((("light", "comes out"), ("the cloud takes", "its new shape"), ("the liquid takes", "up the first heat"), ("S$_2$", "becomes S$_1$"), ("you", "blink"))):
        x = 0.1 + 2.68 * k
        card(c, x, 3.7, x + 2.54, 5.7)
        for j, s in enumerate(two):
            words(c, x + 1.27, 4.95 - 0.52 * j, s)
    scale(c, 0.6, 12.9, -15, 0, 1.4, NAMES)


@figure("p9-02-one-photon-at-a-time", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four fields. 1, flash: a violet arrow hits a molecule, and the clock shows zero. 2, wait: the molecule has a star, and the hand of the clock runs. 3, stop: a blue photon reaches the detector, and the clock shows 1.7 nanoseconds. 4, mark: one new square stands in the fourth of the boxes from left to right.")
def photon(c):
    """P9, Chapter 2, fig:jab-one-photon. The time 1.7 ns is invented."""
    page(c, FULL, 2.6)

    def watch(x, y, turn, s):
        c.circle((x, y), 0.55, color=INK, width=1.4, fill="white")
        c.segment((x, y + 0.38), (x, y + 0.55), color=INK, width=1.0)
        a = math.radians(90 - 360 * turn)
        c.arrow((x, y), (x + 0.42 * math.cos(a), y + 0.42 * math.sin(a)), color=INK, width=1.3)
        words(c, x, y - 0.9, s)

    def molecule(x, y, up):
        c.circle((x, y), 0.32, color=INK, fill=tint(SPIN if up else GREY, 0.65), width=1.0)
        if up:
            star(c, x, y, 0.22)

    for k, s in enumerate(("1: flash", "2: wait", "3: stop", "4: mark")):
        x = 0.1 + 3.33 * k
        m = x + 1.6
        card(c, x, 0.1, x + 3.2, 6.5)
        words(c, m, 6.05, bold(s))
        if k == 0:
            light(c, (x + 0.3, 4.4), (m - 0.4, 4.4), color=LIGHT)
            molecule(m, 4.4, False)
        elif k == 1:
            molecule(m, 4.4, True)
        elif k == 2:
            molecule(x + 0.55, 4.4, False)
            light(c, (x + 0.95, 4.4), (x + 2.3, 4.4))
            c.rounded_rect(x + 2.35, 3.85, x + 2.95, 4.95, 0.08, color=INK, width=1.3, fill=tint(GREY, 0.7))
            words(c, m + 0.75, 5.3, "detector")
        if k < 3:
            watch(m, 2.1, (0.0, 0.2, 0.34)[k], ("0 ns", "it runs", "1.7 ns")[k])
        else:
            x0, y0, w = x + 0.35, 1.5, 0.42
            for j, n in enumerate((5, 4, 4, 2, 2, 1)):
                for i in range(n):
                    c.rounded_rect(x0 + w * j + 0.03, y0 + w * i + 0.03, x0 + w * (j + 1) - 0.03, y0 + w * (i + 1) - 0.03, 0.03, color=GREY, width=0.7, fill=tint(GREY, 0.65))
            c.rounded_rect(x0 + 3 * w + 0.03, y0 + 2 * w + 0.03, x0 + 4 * w - 0.03, y0 + 3 * w - 0.03, 0.03, color=GLOW, width=1.0, fill=GLOW)
            c.arrow((x0 + 3.5 * w, 4.4), (x0 + 3.5 * w, y0 + 3 * w + 0.1), color=GLOW, width=1.2)
            words(c, x0 + 3.5 * w, 4.7, "1.7 ns", color=GLOW)
            c.segment((x0 - 0.1, y0), (x0 + 6 * w + 0.1, y0), color=INK, width=1.0)
            for j in range(0, 7, 2):
                c.segment((x0 + w * j, y0 - 0.1), (x0 + w * j, y0), color=INK, width=0.8)
                words(c, x0 + w * j, y0 - 0.38, str(j // 2))
            words(c, m, 0.55, "time, ns")


@figure("p9-02-dice-sheet", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A sheet with 120 empty squares in eight rows of fifteen. Below stand empty lines for the sums of L, H, T and N and for all throws. At the top is a line for the name of the run.")
def sheet(c):
    """P9, Chapter 2, fig:jab-dice-sheet."""
    page(c, FULL, 3.5)
    words(c, 0.75, 8.5, "Run", pos="right")
    c.segment((1.6, 8.3), (3.2, 8.3), color=INK, width=0.8)
    words(c, 13.2, 8.5, "one square = one molecule", pos="left", color=GREY)
    w, h, x0, top = 0.83, 0.83, 0.75, 8.1
    for j in range(8):
        words(c, x0 - 0.12, top - h * (j + 0.5), str(15 * j + 1), pos="left", color=GREY, size="footnotesize")
    for j in range(9):
        c.segment((x0, top - h * j), (x0 + 15 * w, top - h * j), color=INK, width=0.8)
    for k in range(16):
        c.segment((x0 + w * k, top), (x0 + w * k, top - 8 * h), color=INK, width=0.8)
    for x, s in ((0.75, "L"), (2.9, "H"), (5.05, "T"), (7.2, "N"), (9.35, "all throws")):
        words(c, x, 0.75, bold(s), pos="right")
        a = x + (0.45 if len(s) == 1 else 2.0)
        c.segment((a, 0.55), (x + 1.8 if len(s) == 1 else 13.2, 0.55), color=INK, width=0.8)
