"""A3, Chapter 3, Section 3 and a problem: from a height to an amount, the slope, and the factor for few blanks."""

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
    SB,
    SHORT,
    SLOPE,
    Plot,
    Z,
    above,
    figure,
    hill,
    model,
    page,
    rect,
    student,
    table,
    tail,
    tint,
    words,
)


def way(c, p, y, x, color, width=1.8):
    """From a height at the left to the calibration line and down to the amount."""
    c.path((p.at(0, y), p.at(x, y), p.at(x, p.ys[0] + 0.12)), color=color, width=width, arrow="->")


@figure("a3-03-from-signal-to-amount", size=(FULL, 2.9), kind="graph",
        alt="A calibration line rises from 40 counts at zero to 52 at 3 micrograms in a litre. A grey band from 38 to 42 counts is the scatter of the blank. One arrow goes from 43.3 counts to the line and down to 0.82. A second one goes from 46.6 counts to the line and down to 1.6, the detection limit.")
def machine(c):
    page(c, FULL, 2.9)
    top = MB + 2 * Z * SB
    assert round(top, 1) == 46.6 and abs((top - MB) / SLOPE - LIMIT) < 1e-12
    p = Plot(c, (2.6, 1.25, 12.9, 6.1), (0, 3), (36, 52.5))
    (x0, y0), (x1, y1) = p.at(0, MB - SB), p.at(3, MB + SB)
    rect(c, x0, y0, x1, y1, tint(BLANK, 0.8))
    p.axes((0, 0.5, 1, 2, 2.5, 3), (36, 40, 44, 48, 52), f"amount, {SHORT}", "reading, counts")
    p.points((0, 3), (MB, MB + 3 * SLOPE), INK, 2.0)
    way(c, p, LINE, Z * SB / SLOPE, DISTURB)
    way(c, p, top, LIMIT, ANALYTE)
    p.text(0.08, LINE + 0.62, "line, 43.3", DISTURB, pos="right")
    p.text(0.08, top + 0.62, "seldom missed, 46.6", ANALYTE, pos="right")
    p.text(0.86, 37.0, "0.82", DISTURB, pos="right")
    p.text(1.69, 37.0, "1.6, the detection limit", ANALYTE, pos="right")
    p.text(2.2, 40, "scatter of the blank", GREY)
    p.text(2.42, 50.7, "calibration line", INK, pos="left")
    model(c, 13.3, 6.95)


@figure("a3-03-steep-or-flat", size=(FULL, 2.6), kind="graph",
        alt="Two panels with the same grey band of scatter about 40 counts. Left the calibration line is steep, 4 counts for a microgram in a litre, and the arrow from 46.6 counts comes down at 1.6. Right the line is flat, 2 counts, and the same arrow comes down at 3.3.")
def steep(c):
    page(c, FULL, 2.6)
    top = MB + 2 * Z * SB
    for x0, slope, said, low in ((0.95, 4, "steep, 4 counts", "1.6"), (7.55, 2, "flat, 2 counts", "3.3")):
        limit = (top - MB) / slope
        assert f"{limit:.1f}" == low
        p = Plot(c, (x0, 1.2, x0 + 5.6, 5.0), (0, 5), (36, 52))
        (a, b), (d, e) = p.at(0, MB - SB), p.at(5, MB + SB)
        rect(c, a, b, d, e, tint(BLANK, 0.8))
        p.axes(range(6), (36, 40, 44, 48, 52), f"amount, {SHORT}", "")
        end = min(5, 12 / slope)
        p.points((0, end), (MB, MB + slope * end), INK, 2.0)
        way(c, p, top, limit, ANALYTE)
        p.text(limit + 0.1, 37.0, rf"\textbf{{{low}}}", ANALYTE, pos="right")
        words(c, x0 + 2.8, 5.45, said)
    words(c, 0.1, 6.2, "reading, counts", pos="right")
    model(c, 13.3, 6.2)


@figure("a3-03-check-find-the-limit", size=(NARROW, 2.7), kind="graph",
        alt="A calibration line from 20 counts at zero to 45 counts at 5 micrograms in a litre, over a pale grid. A grey band about the blank reaches from 17 to 23 counts.")
def find(c):
    page(c, NARROW, 2.7)
    assert round(2 * Z * 3 / 5, 1) == 2.0
    p = Plot(c, (1.3, 1.2, 11.5, 5.8), (0, 5), (10, 46))
    (a, b), (d, e) = p.at(0, 17), p.at(5, 23)
    rect(c, a, b, d, e, tint(BLANK, 0.75))
    for x in range(1, 6):
        c.segment(p.at(x, 10), p.at(x, 46), color=tint(GREY, 0.75), width=0.4)
    p.axes(range(6), (10, 20, 30, 40), f"amount, {SHORT}", "reading, counts", grid=True)
    p.points((0, 5), (20, 45), INK, 2.0)
    p.dots((0,), (20,), 3.4, BLANK, hollow=True)
    p.text(4.0, 20, "scatter of the blank", GREY)
    model(c, 11.9, 6.4)


@figure("a3-03-factor-for-few-blanks", size=(FULL, 2.8), kind="graph",
        alt="Two falling curves over the number of blanks from 3 to 30. The upper one, for 1 percent, falls from 7 over 3.14 at seven blanks to 2.46 and nears a broken line at 2.33. The lower one, for 5 percent, falls from 2.9 over 1.94 at seven blanks to 1.70 and nears a broken line at 1.64. Eight filled points lie on the upper curve.")
def factor(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.2, 1.2, 12.9, 6.1), (2, 30.5), (0, 7.2))
    p.axes((3, 5, 7, 10, 15, 20, 25, 30), range(8), "number of blanks", "factor $t$", grid=True)
    n = range(3, 31)
    one, five = [student(0.01, k - 1) for k in n], [student(0.05, k - 1) for k in n]
    for k, w in ((5, 2.132), (7, 1.943), (8, 1.895), (10, 1.833), (20, 1.729)):
        assert abs(five[k - 3] - w) < 6e-4, k
    book = [(int(r["blanks"]), float(r["t99"])) for r in table("epa-t-values/extract/t99.csv") if int(r["blanks"]) <= 30]
    assert len(book) == 8
    for k, w in book:
        assert abs(one[k - 3] - w) < 6e-4, k
    p.points(n, one, DISTURB, 1.8)
    p.points(n, five, ANALYTE, 1.8)
    p.level(2.326, color=DISTURB, width=0.8)
    p.level(Z, color=ANALYTE, width=0.8)
    p.dots(n, five, 2.0, ANALYTE, hollow=True)
    p.dots([k for k in n if k not in dict(book)], [v for k, v in zip(n, one, strict=True) if k not in dict(book)], 2.0, DISTURB, hollow=True)
    p.dots([k for k, _ in book], [v for _, v in book], 3.4, DISTURB)
    p.text(5.2, 4.6, "1 percent of false alarms", DISTURB, pos="right")
    p.text(13, 1.0, "5 percent of false alarms", ANALYTE, pos="right")
    p.text(16, 3.4, "filled: printed in the rules", DISTURB, pos="right")


@figure("a3-03-problem-two-methods", size=(FULL, 2.5), kind="graph",
        alt="Two panels with two bell curves each. Left, one minute for a reading: a wide grey bell at 50 counts, a wide blue one at 60, and the line at 59.9 through the middle of the blue one. Right, sixteen minutes: a narrow grey bell at 20 counts, a narrow blue one at 25, and the line at 22.5 between them.")
def methods(c):
    page(c, FULL, 2.5)
    for x0, m, s, water, xs, ticks, line, said, miss in ((0.4, 50, 6, 60, (30, 80), (30, 40, 50, 60, 70, 80), "59.9", "1 minute for a reading", 50), (7.1, 20, 1.5, 25, (15, 30), (15, 20, 25, 30), "22.5", "16 minutes for a reading", 5)):
        at = m + Z * s
        assert abs(at - float(line)) < 0.05 and abs(100 * above((water - at) / s) - miss) < 1
        p = Plot(c, (x0, 1.2, x0 + 6.0, 4.7), xs, (0, 1.16))
        p.axes(ticks, (), "reading, counts", "", left=False)
        hill(p, m, s, BLANK, dash="dashed", pale=0.92)
        hill(p, water, s, ANALYTE, pale=None)
        tail(p, m, s, at, xs[1], DISTURB)
        p.upright(at, 0, 1.0, INK, 1.8, "solid")
        p.text(at, 1.1, line)
        words(c, x0 + 3.0, 5.4, said)
        p.text(m - 1.5 * s, 0.75, "blank", GREY, pos="left")
        p.text(water + 1.0 * s, 0.85, f"2.5 {SHORT}", ANALYTE, pos="right")
    model(c, 13.3, 6.0)
