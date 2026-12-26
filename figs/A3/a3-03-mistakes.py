"""A3, Chapter 3, Section 2 and the summary: two hills, two mistakes, and a chance that has no wall."""

from _a3_03 import (
    ANALYTE,
    BLANK,
    DISTURB,
    FULL,
    GREY,
    INK,
    LIMIT,
    LINE,
    MB,
    NARROW,
    RIGHT,
    SB,
    SHORT,
    SLOPE,
    WRONG,
    Plot,
    Z,
    above,
    card,
    cross,
    figure,
    hill,
    hook,
    model,
    np,
    page,
    seen,
    tail,
    tint,
    words,
)


@figure("a3-03-two-hills", size=(FULL, 2.8), kind="graph",
        alt="Two bell curves over the reading in counts, a grey one at 40 and a blue one at 44, and an upright line at 43.3. The part of the grey one above the line is hatched: 5 percent false alarms. The part of the blue one below the line is dotted: 36 percent misses.")
def hills(c):
    page(c, FULL, 2.8)
    miss = above((44 - LINE) / SB)
    assert round(100 * miss) == 36 and abs(miss - (1 - seen(1.0))) < 1e-9
    p = Plot(c, (0.8, 1.2, 13.0, 5.6), (33, 51), (0, 1.22))
    p.axes((34, 37, 40, 43, 46, 49), (), "reading, counts", "", left=False)
    hill(p, MB, SB, BLANK, dash="dashed", pale=0.92)
    hill(p, 44, SB, ANALYTE, pale=None)
    tail(p, 44, SB, 33, LINE, ANALYTE, how="dots")
    tail(p, MB, SB, LINE, 51, DISTURB)
    hill(p, 44, SB, ANALYTE, pale=None)
    p.upright(LINE, 0, 1.13, INK, 2.0, "solid")
    p.text(LINE, 1.24, "line, 43.3")
    p.text(37.2, 0.9, "blank, 40", GREY, pos="left")
    p.text(46.6, 0.9, f"1.0 {SHORT}, 44", ANALYTE, pos="right")
    p.text(35.2, 0.52, "missed, 36 percent", ANALYTE, pos="center")
    c.arrow(p.at(35.6, 0.43), p.at(41.7, 0.2), color=ANALYTE, width=0.9)
    p.text(49.2, 0.55, "false alarm,", DISTURB)
    p.text(49.2, 0.44, "5 percent", DISTURB)
    c.arrow(p.at(47.6, 0.42), p.at(43.9, 0.07), color=DISTURB, width=0.9)
    model(c, 13.3, 6.7)


@figure("a3-03-smoke-alarm", size=(FULL, 2.7), kind="drawing",
        alt="Two panels with the same jagged record of the smoke in a kitchen: small bumps from toast, and at the end a high rise from a fire. Left the alarm line lies low: it cries at each toast, five times. Right the line lies so high that the rise of the fire stays below it: it is silent.")
def smoke(c):
    page(c, FULL, 2.7)
    t = np.linspace(0, 10, 400)
    y = 0.5 + 0.12 * np.sin(5.1 * t) + 0.08 * np.sin(11.7 * t + 1)
    for at, h in ((1.2, 1.7), (2.9, 1.3), (4.3, 2.0), (6.1, 1.5)):
        y = y + h * np.exp(-((t - at) ** 2) / 0.05)
    y = y + 4.4 / (1 + np.exp(-(t - 8.7) * 3.2))
    for x0, line, said, end in ((0.5, 1.25, "cries at each toast", "somebody takes the battery out"), (7.2, 5.9, "sleeps while the curtain burns", "nobody hears of the fire")):
        p = Plot(c, (x0, 1.3, x0 + 5.7, 5.0), (0, 10), (0, 6.6))
        p.axes((), (), "", "")
        p.points(t, y, GREY, 1.4)
        p.level(line, color=INK, width=2.0, dash="solid")
        p.text(6.7, line + 0.42, "line", pos="right")
        high = np.flatnonzero((y[1:] > line) & (y[:-1] <= line))
        assert len(high) == (5 if line < 2 else 0) and y.max() < 5.9
        for k in high:
            a = p.at(float(t[k]) + 0.1, 0)[0]
            c.text((a + 0.03, p.v(3.3 if t[k] < 7 else 5.9)), r"\textbf{!}", color=DISTURB, gap=0)
        words(c, x0 + 2.85, 5.65, said)
        words(c, x0 + 2.85, 0.45, end, "mutedtext")
        p.text(2.75, -0.55, "toast", GREY)
        p.text(9.0, -0.55, "fire", GREY)
    model(c, 13.3, 6.5)


@figure("a3-03-two-mistakes-table", size=(NARROW, 2.5), kind="drawing",
        alt="A table with two rows, what was said, and two columns, what is there. Said found and it is there: right, with a hook. Said found and it is not there: false alarm, with a cross. Said not detected and it is there: a miss, with a cross. Said not detected and it is not there: right, with a hook.")
def fields(c):
    page(c, NARROW, 2.5)
    words(c, 7.55, 5.95, "what is there")
    words(c, 5.4, 5.35, "nothing", GREY)
    words(c, 9.7, 5.35, "the substance", ANALYTE)
    words(c, 1.6, 5.35, "what is said")
    for y, said in ((4.0, "``found''"), (1.7, "``not detected''")):
        words(c, 1.6, y, said)
    cells = ((3.4, 2.95, "false alarm", WRONG), (7.7, 2.95, "right", RIGHT), (3.4, 0.65, "right", RIGHT), (7.7, 0.65, "a miss", WRONG))
    for x, y, said, ink in cells:
        card(c, x, y, x + 4.0, y + 2.05, ink, tint(ink, 0.9), 1.4 if ink == WRONG else 0.9)
        words(c, x + 2.35, y + 1.02, said, ink)
        (cross if ink == WRONG else hook)(c, x + 0.75, y + 1.02, 0.22, ink)


@figure("a3-03-check-which-mistake", size=(FULL, 2.7), kind="drawing",
        alt="Four cards A to D, each with what is there and what is said. A: water without iron, and the report says iron found. B: soup with salt in it, and the cook says there is none. C: a cup with caffeine, and the test strip does not turn. D: copper with 50 micrograms in a litre, and the report says copper found, 58.")
def stories(c):
    page(c, FULL, 2.7)
    rows = (("A", "water without iron", "``iron found''"), ("B", "soup with salt", "``no salt in it''"), ("C", "a cup with caffeine", "strip does not turn"), ("D", "copper, 50 µg/L", "``copper found, 58 µg/L''"))
    for k, (name, there, said) in enumerate(rows):
        x, y = 0.15 + 6.65 * (k % 2), 3.55 - 3.35 * (k // 2)
        card(c, x, y, x + 6.45, y + 3.05, GREY)
        words(c, x + 0.4, y + 2.6, rf"\textbf{{{name}}}")
        words(c, x + 1.2, y + 1.9, "there", "mutedtext", pos="right")
        words(c, x + 2.35, y + 1.9, there, ANALYTE, pos="right")
        words(c, x + 1.2, y + 0.85, "said", "mutedtext", pos="right")
        words(c, x + 2.35, y + 0.85, said, pos="right")
        c.segment((x + 1.2, y + 1.38), (x + 6.1, y + 1.38), color=tint(GREY, 0.5), width=0.6)


@figure("a3-03-sample-on-the-line", size=(FULL, 2.5), kind="graph",
        alt="A grey broken bell curve at 40 counts and a blue one at 43.3 counts. The upright line goes through the middle of the blue one. Its left half is dotted and called missed, its right half is called found.")
def half(c):
    page(c, FULL, 2.5)
    amount = Z * SB / SLOPE
    assert abs(seen(amount) - 0.5) < 1e-12 and abs(MB + SLOPE * amount - LINE) < 1e-12
    p = Plot(c, (0.8, 1.2, 13.0, 4.9), (33, 51), (0, 1.2))
    p.axes((34, 37, 40, 43, 46, 49), (), "reading, counts", "", left=False)
    hill(p, MB, SB, BLANK, dash="dashed", pale=None)
    hill(p, LINE, SB, ANALYTE, pale=0.9)
    tail(p, LINE, SB, 33, LINE, ANALYTE, how="dots")
    p.upright(LINE, 0, 1.14, INK, 2.0, "solid")
    p.text(LINE, 1.25, "line, 43.3")
    p.text(37.2, 0.9, "blank", GREY, pos="left")
    p.text(45.8, 0.9, f"0.82 {SHORT}", ANALYTE, pos="right")
    p.text(35.4, 0.5, "missed, half", ANALYTE)
    c.arrow(p.at(36.4, 0.42), p.at(41.7, 0.25), color=ANALYTE, width=0.9)
    p.text(49.4, 0.5, "found, half", ANALYTE)
    c.arrow(p.at(48.4, 0.42), p.at(45.0, 0.25), color=ANALYTE, width=0.9)
    model(c, 13.3, 5.9)


@figure("a3-03-misconception-wall", size=(FULL, 2.7), kind="graph",
        alt="The chance in percent to call a glass a signal, against the amount of manganese from 0 to 3 micrograms in a litre. A smooth curve rises from 5 percent over 50 percent at 0.82 to 95 percent at 1.6 and then to nearly 100. A broken line shows the imagined wall: zero up to 1.6, then a jump to 100.")
def wall(c):
    page(c, FULL, 2.7)
    marks = (0, 0.2, 0.4, 0.8224, 1, 1.2, 1.645, 2, 2.5)
    assert [round(100 * seen(a)) for a in marks] == [5, 11, 20, 50, 64, 77, 95, 99, 100]
    p = Plot(c, (1.4, 1.2, 13.0, 5.6), (0, 3), (0, 104))
    p.axes((0, 0.5, 1, 1.5, 2, 2.5, 3), (0, 25, 50, 75, 100), f"amount of manganese, {SHORT}", "called a signal, percent")
    p.points((0, LIMIT, LIMIT, 3), (0.8, 0.8, 100, 100), DISTURB, 1.8, dash="dashed")
    a = np.linspace(0, 3, 150)
    p.points(a, [100 * seen(v) for v in a], ANALYTE, 2.4)
    for v in (0, Z * SB / SLOPE, LIMIT):
        p.dots((v,), (100 * seen(v),), 3.4, ANALYTE)
    p.text(0.03, 25, "5 percent", ANALYTE, pos="right")
    p.text(0.75, 56, "50 percent at 0.82", ANALYTE, pos="left")
    p.text(1.72, 88, "95 percent at 1.6", ANALYTE, pos="right")
    p.text(1.72, 40, "the wall that", DISTURB, pos="right")
    p.text(1.72, 31, "many people imagine", DISTURB, pos="right")


@figure("a3-03-summary-two-lines", size=(FULL, 2.6), kind="graph",
        alt="Two bell curves of the same width, a grey one for the blanks at 40 counts and a blue one for a sample at the detection limit at 46.6 counts. The critical level stands at 43.3 between them. A hatched tail of the grey one lies above it, a dotted tail of the blue one below it, 5 percent each.")
def two(c):
    page(c, FULL, 2.6)
    top = MB + 2 * Z * SB
    assert round(top, 1) == 46.6 and abs(seen(LIMIT) - 0.95) < 1e-12
    p = Plot(c, (0.8, 1.35, 13.0, 5.1), (33, 53.6), (0, 1.2))
    p.axes((), (), "", "", left=False)
    hill(p, MB, SB, BLANK, dash="dashed", pale=0.92)
    hill(p, top, SB, ANALYTE, pale=0.92)
    tail(p, MB, SB, LINE, 53, DISTURB)
    tail(p, top, SB, 33, LINE, ANALYTE, how="dots")
    p.upright(LINE, 0, 1.12, INK, 2.0, "solid")
    for x, a, b, ink in ((MB, "blank", "40", GREY), (LINE, "line", "43.3", INK), (top, "limit", "46.6", ANALYTE)):
        p.c.segment((p.u(x), 1.26), (p.u(x), 1.35), color=INK, width=0.7)
        words(c, p.u(x), 1.0, a, ink)
        words(c, p.u(x), 0.55, b, ink)
    p.text(36.0, 0.62, "missed,", ANALYTE, pos="left")
    p.text(36.0, 0.5, "5 percent", ANALYTE, pos="left")
    c.arrow(p.at(36.2, 0.5), p.at(42.6, 0.07), color=ANALYTE, width=0.9)
    p.text(50.6, 0.62, "false alarm,", DISTURB, pos="right")
    p.text(50.6, 0.5, "5 percent", DISTURB, pos="right")
    c.arrow(p.at(50.4, 0.5), p.at(44.1, 0.07), color=DISTURB, width=0.9)
    model(c, 13.3, 6.1)
