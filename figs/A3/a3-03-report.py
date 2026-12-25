"""A3, Chapter 3, Section 4 and a problem: the error near the floor, the zones, and the words of a report."""

from _a3_03 import (
    ANALYTE,
    BLANK,
    DISTURB,
    FULL,
    GREY,
    INK,
    LIMIT,
    NARROW,
    RIGHT,
    SB,
    SHORT,
    SLOPE,
    Plot,
    Z,
    card,
    figure,
    model,
    np,
    page,
    rect,
    tint,
    words,
)

LINE_AT, FULL_NUMBER = Z * SB / SLOPE, 10 * SB / SLOPE       # 0.82 and 5.0 micrograms in a litre
assert FULL_NUMBER == 5.0


@figure("a3-03-error-near-the-floor", size=(FULL, 2.6), kind="graph",
        alt="The scatter of one reading as a share of the amount, against the amount from 0 to 10 micrograms in a litre. The curve comes down from 100 percent at 0.5, is at 30 percent at the detection limit of 1.6, at 10 percent at 5.0, and at 5 percent at 10.")
def error(c):
    page(c, FULL, 2.6)
    share = lambda x: 100 * SB / SLOPE / x
    assert round(share(LIMIT)) == 30 and share(5) == 10 and share(0.5) == 100
    p = Plot(c, (1.3, 1.2, 12.9, 5.5), (0, 10), (0, 105))
    p.axes(range(0, 11, 2), (0, 25, 50, 75, 100), f"amount, {SHORT}", "scatter of one reading, percent of the amount", grid=True)
    x = np.linspace(0.5, 10, 200)
    p.points(x, share(x), ANALYTE, 2.2)
    for at, y, said in ((LIMIT, 30, "detection limit, 1.6: 30 percent"), (5, 10, "limit of quantification, 5.0: 10 percent")):
        p.upright(at, 0, share(at))
        p.dots((at,), (share(at),), 3.6, INK)
        p.text(at + 0.2, y + 10, said, pos="right")
    model(c, 13.3, 6.2)


@figure("a3-03-three-zones", size=(FULL, 2.0), kind="drawing",
        alt="A scale of readings from zero to 8 micrograms in a litre in three zones. Below 0.82: not detected, less than 1.6. From 0.82 to 5.0: found, the number is rough. Above 5.0: a number with its uncertainty.")
def zones(c):
    page(c, FULL, 2.0)
    p = Plot(c, (0.5, 1.2, 13.0, 3.6), (-0.8, 8.2), (0, 1))
    for a, b, ink in ((-0.8, LINE_AT, BLANK), (LINE_AT, FULL_NUMBER, DISTURB), (FULL_NUMBER, 8.2, RIGHT)):
        rect(c, p.u(a), 1.2, p.u(b), 3.6, tint(ink, 0.84))
    p.axes((0, LINE_AT, 2, 3, 4, 5, 6, 7, 8), (), f"reading, {SHORT}", "", fx=lambda v: f"{v:.2f}" if v == LINE_AT else f"{v:g}", left=False)
    for at in (LINE_AT, FULL_NUMBER):
        c.segment((p.u(at), 1.2), (p.u(at), 3.95), color=INK, width=1.8)
    words(c, p.u(LINE_AT), 4.3, "line")
    words(c, p.u(FULL_NUMBER), 4.3, "limit of quantification")
    for x, rows, ink in ((0.0, ("not", "detected,", "less than 1.6"), INK), (2.9, ("found,", "the number", "is rough"), DISTURB), (6.6, ("a number", "with its", "uncertainty"), RIGHT)):
        for k, said in enumerate(rows):
            words(c, p.u(x), 3.1 - 0.68 * k, said, ink)
    model(c, 13.3, 4.75)


def sheet(c, width, top, bottom, title):
    rect(c, 0.3, bottom, width - 0.3, top, "white", GREY, 1.0)
    words(c, 0.75, top - 0.5, rf"\textbf{{{title}}}", pos="right")
    c.segment((0.75, top - 0.9), (width - 0.75, top - 0.9), color=GREY, width=0.6)


@figure("a3-03-words-for-a-report", size=(FULL, 2.7), kind="drawing",
        alt="A table of five results and the words of the report. 7.3: 7.3 plus or minus 0.5 micrograms in a litre. 2.9: found, less than 5.0. 0.3: not detected, less than 1.6. Minus 0.4: not detected, less than 1.6. The bottle broke: not measured.")
def report(c):
    page(c, FULL, 2.7)
    words(c, 0.5, 6.35, "in the notebook", "mutedtext", pos="right")
    words(c, 5.6, 6.35, "in the report", "mutedtext", pos="right")
    rows = (("7.3", rf"$7.3 \pm 0.5$ {SHORT}", RIGHT), ("2.9", f"found, less than 5.0 {SHORT}", DISTURB), ("0.3", f"not detected, less than 1.6 {SHORT}", BLANK), ("$-$0.4", f"not detected, less than 1.6 {SHORT}", BLANK), ("the bottle broke", "not measured", INK))
    for k, (note, said, ink) in enumerate(rows):
        y = 5.4 - 1.13 * k
        words(c, 0.5, y, note, pos="right")
        c.arrow((3.6, y), (5.0, y), color=GREY, width=1.0)
        card(c, 5.4, y - 0.42, 13.1, y + 0.42, ink, tint(ink, 0.92))
        words(c, 5.8, y, said, pos="right")
    model(c, 13.3, 6.35)


@figure("a3-03-zeros-in-a-mean", size=(FULL, 2.7), kind="graph",
        alt="Three panels with the same ten wells. Six filled dots at 1.9, 2.2, 2.4, 3.0, 3.5 and 5.0 are the same in all. Four hollow dots lie at zero in the left panel, at 0.8 in the middle and at 1.6 in the right one. A line marks the mean: 1.8, 2.1 and 2.4.")
def zeros(c):
    page(c, FULL, 2.7)
    wells = (1.9, 2.2, 2.4, 3.0, 3.5, 5.0)
    for j, (put, said, want) in enumerate(((0, "as zero", "1.8"), (0.8, "as half of the limit", "2.1"), (1.6, "as the limit", "2.4"))):
        mean = (sum(wells) + 4 * put) / 10
        assert f"{mean:.1f}" == want
        x0 = 1.0 + 4.2 * j
        p = Plot(c, (x0, 0.7, x0 + 3.8, 4.9), (0, 11), (-0.3, 5.4))
        p.axes((), range(6) if j == 0 else (), "", "", bottom=False)
        p.level(0, color=tint(GREY, 0.5), dash="solid", width=0.6)
        p.level(mean, color=INK, width=1.8, dash="solid")
        p.dots(range(1, 5), (put,) * 4, 3.2, DISTURB, hollow=True)
        p.dots(range(5, 11), wells, 3.2, ANALYTE)
        p.text(0.3, mean + 0.42, rf"mean \textbf{{{want}}}", pos="right")
        words(c, x0 + 1.9, 5.35, said)
    words(c, 0.1, 6.2, f"manganese, {SHORT}", pos="right")
    model(c, 13.3, 6.2)


def lines(c, rows, top, step, mark=None):
    for k, (what, said) in enumerate(rows):
        y = top - step * k
        words(c, 0.8, y, what, pos="right")
        words(c, 4.2, y, said, pos="right")


@figure("a3-03-check-repair-a-report", size=(NARROW, 2.3), kind="drawing",
        alt="A report with four lines. A: manganese 7.3 plus or minus 0.5 micrograms in a litre. B: zinc not detected. C: copper 0. D: nickel not measured, bottle lost.")
def repair(c):
    page(c, NARROW, 2.3)
    sheet(c, 12.1, 5.2, 0.3, "Tap water, kitchen")
    lines(c, ((r"\textbf{A}\quad manganese", rf"$7.3 \pm 0.5$ {SHORT}"), (r"\textbf{B}\quad zinc", "not detected"), (r"\textbf{C}\quad copper", f"0 {SHORT}"), (r"\textbf{D}\quad nickel", "not measured, bottle lost")), 3.75, 0.88)
    model(c, 11.9, 5.55)


@figure("a3-03-problem-water-report", size=(NARROW, 2.8), kind="drawing",
        alt="A report about tap water with six lines. Calcium 46.2183 milligrams in a litre. Iron 0.12 plus or minus 0.01 milligrams in a litre. Copper 0. Manganese not detected. Zinc minus 0.3 micrograms in a litre. Nickel not detected.")
def water(c):
    page(c, NARROW, 2.8)
    sheet(c, 12.1, 6.5, 0.3, "Tap water")
    lines(c, (("calcium", "46.2183 mg/L"), ("iron", r"$0.12 \pm 0.01$ mg/L"), ("copper", "0"), ("manganese", "not detected"), ("zinc", rf"$-$0.3 {SHORT}"), ("nickel", "not detected")), 5.1, 0.82)
    model(c, 11.9, 6.85)


@figure("a3-03-answer-water-report", size=(NARROW, 2.8), kind="drawing",
        alt="The repaired report. Calcium 46 plus or minus 1 milligrams in a litre. Iron 0.12 plus or minus 0.01 milligrams in a litre. Copper not detected, less than 5 micrograms in a litre. Manganese not detected, less than 1.6. Zinc not detected, less than 2. Nickel not measured.")
def answer(c):
    page(c, NARROW, 2.8)
    assert round(46.2183 * 0.02) == 1
    sheet(c, 12.1, 6.5, 0.3, "Tap water")
    lines(c, (("calcium", r"$46 \pm 1$ mg/L"), ("iron", r"$0.12 \pm 0.01$ mg/L"), ("copper", f"not detected, less than 5 {SHORT}"), ("manganese", f"not detected, less than 1.6 {SHORT}"), ("zinc", f"not detected, less than 2 {SHORT}"), ("nickel", "not measured")), 5.1, 0.82)
    model(c, 11.9, 6.85)
