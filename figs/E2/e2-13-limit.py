"""E2, Chapter 13: hills, lines and rulers, two rounds of one search, and lists with gaps."""

from _e2_13 import (
    BACK,
    COMPUTED,
    DIRT,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    INVENTED,
    LINE,
    MEASURED,
    STUFF,
    WATER,
    Plot,
    below,
    figure,
    glass,
    lines,
    math,
    mix,
    np,
    page,
    person,
    rect,
    rows,
    rule,
    sheet,
    spread,
    tint,
    way,
    words,
)

COLOURS = "real"
VIOLET = "#6D28D9"
WORKS = rows("E2/two-rounds/extract/works.csv")
ALL = len(WORKS)
FIRST = sum(int(r["first_found"]) > 0 for r in WORKS)
SECOND = sum(int(r["second_found"]) > 0 for r in WORKS)
AGAIN = sum(int(r["second_found"]) > 0 and float(r["second_highest_ng_L"]) >= 20 for r in WORKS)
assert (ALL, FIRST, SECOND, AGAIN) == (4435, 115, 785, 33)


@figure("e2-13-look-here-first", size=(FULL, 2.9), kind="graph",
        alt="Two fields of 444 small squares, one square for ten water works. In the left one, the first round, eleven and a half squares are dark: PFOA was found in 115 of 4435 works. In the right one, the second round, 78 and a half are dark: 785 works.")
def look(c):
    page(c, FULL, 2.9)
    s, across = 0.225, 27
    for x0, name, n in ((0.45, "first round", FIRST), (7.0, "second round", SECOND)):
        words(c, x0 + 3.0, 6.95, rf"\textbf{{{name}}}")
        words(c, x0 + 3.0, 6.4, f"found in {n} works", STUFF)
        for k in range(math.ceil(ALL / 10)):
            i, j = k % across, k // across
            a, b = x0 + s * i, 5.7 - s * j
            share = min(1, ALL / 10 - k)
            rect(c, a, b, a + 0.185 * share, b + 0.185, "#E2E5E9", None, layer=FILL)
            dark = min(1, max(0, n / 10 - k))
            if dark:
                rect(c, a, b, a + 0.185 * dark, b + 0.185, STUFF, None, layer=FILL)
    words(c, 6.73, 1.15, "each square: 10 water works; dark: PFOA found", GREY)
    words(c, 6.73, 0.5, "the same 4435 water works both times")


# ------------------------------------------------------------------------------------------------ hills and rulers
def hill(p, mean, s, color, k=0.75, dash="solid"):
    x = np.linspace(mean - 4 * s, mean + 4 * s, 200)
    y = np.exp(-((x - mean) / s) ** 2 / 2) / s
    p.c.polygon([p.at(u, v) for u, v in zip(x, y, strict=True)], fill=tint(color, k), color=None, layer=BACK)
    p.points(x, y, color, 1.5, dash)


@figure("e2-13-three-hills", size=(FULL, 3.6), kind="graph",
        alt="Two panels with one axis, the signal as a concentration. Above, a clean trip: a narrow hill for bench water at 0.05, a hill for the field blank at 0.08, the line at 0.15, and the hill of the sample at 0.28, wholly right of the line. Below, a dirty trip: the field blank is a wide low hill around 0.25, its line at 0.50, and the hill of the sample around 0.45, more than half of it left of the line.")
def three_hills(c):
    page(c, FULL, 3.6)
    amount, bench, s0 = 0.2, 0.05, 0.02
    for k, (dirt, name) in enumerate(((0.03, "a clean trip"), (0.2, "a dirty trip"))):
        y0 = 5.3 if k == 0 else 1.15
        s = math.hypot(s0, 0.4 * dirt)
        high = 21
        p = Plot(c, (0.7, y0, 12.9, y0 + 3.0), (-0.05, 0.85), (0, high))
        line = bench + dirt + 3 * s
        hill(p, bench, s0, COMPUTED, 0.8)
        hill(p, bench + dirt, s, DIRT, 0.72)
        hill(p, bench + dirt + amount, s, STUFF, 0.8)
        p.upright(line, 0, 19.5, LINE, 1.5)
        p.axes((0, 0.2, 0.4, 0.6, 0.8) if k else (), (), "reading, µg/L" if k else "", "", left=False)
        c.text((12.9, y0 + 2.6), rf"\textbf{{{name}}}", pos="left", gap=0)
        if k == 0:
            p.text(0.035, 20.6, "bench", COMPUTED, pos="left")
            p.text(0.092, 17.6, "field blank", DIRT, pos="right")
            p.text(line + 0.008, 11.8, "line", LINE, pos="right")
            p.text(0.325, 13.5, "sample", STUFF, pos="right")
        else:
            p.text(0.035, 20.6, "bench", COMPUTED, pos="left")
            p.text(0.2, 7.0, "field blank", DIRT)
            p.text(line + 0.012, 17.0, "line", LINE, pos="right")
            p.text(0.56, 6.4, "sample", STUFF, pos="right")


BLANKS = (0.21, 0.35, 0.18, 0.40, 0.27, 0.31, 0.24)


@figure("e2-13-seven-blanks", size=(FULL, 3.1), kind="graph",
        alt="Seven dots for seven blanks, with signals from 0.18 to 0.40. A thin line at their mean, 0.28, and a dashed line at 0.515, three standard deviations above. An arrow of three steps of 0.078 goes from the mean to the line. The right scale is the concentration: 0 at the mean and 0.28 micrograms per litre at the line.")
def seven(c):
    page(c, FULL, 3.1)
    mean, s = float(np.mean(BLANKS)), float(np.std(BLANKS, ddof=1))
    line = mean + 3 * s
    p = Plot(c, (1.5, 1.15, 10.2, 7.0), (0.3, 9.6), (0, 0.7))
    p.axes(range(1, 8), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7), "number of the blank", "signal")
    rect(c, *p.at(0.3, mean - s), *p.at(9.6, mean + s), mix(COMPUTED, 0.88), None, layer=BACK)
    p.level(mean, color=COMPUTED, width=1.2, dash="solid")
    p.level(line, color=LINE, width=1.6)
    p.dots(range(1, 8), BLANKS, 3.4, INVENTED, hollow=True)
    for k in range(3):
        way(c, p.at(8.4, mean + k * s), p.at(8.4, mean + (k + 1) * s), colour=LINE, width=1.4, head=0.2)
        p.text(8.55, mean + (k + 0.5) * s, "$s$", LINE, pos="right")
    p.text(0.5, line + 0.035, "from here on: found", LINE, pos="right")
    p.text(7.6, mean + 0.03, "mean", COMPUTED)
    x = 10.2
    c.segment((x, p.at(0, mean)[1]), (x, 7.0), color=INK, width=0.8)
    for v in (0, 0.1, 0.2, 0.3, 0.4):
        y = p.at(0, mean + 0.85 * v)[1]
        c.segment((x, y), (x + 0.09, y), color=INK, width=0.6)
        words(c, x + 0.2, y, f"{v:g}", pos="right", size=FINE)
    words(c, 13.0, 7.3, "concentration, µg/L", pos="left")
    y = p.at(0, line)[1]
    words(c, x + 1.0, y, r"\textbf{0.28 µg/L}", LINE, pos="right")


@figure("e2-13-two-limits", size=(FULL, 2.2), kind="drawing",
        alt="A ruler for mercury in water from 0 to 1 nanogram per litre with two lines. From 0 to 0.2: not detected. From 0.2 to 0.5: found, but no number. From 0.5 on: a number.")
def two_limits(c):
    page(c, FULL, 2.2)
    x = lambda v: 0.8 + 11.7 * v
    y = 1.75
    for a, b, k, said in ((0, 0.2, 0.93, ("not detected",)), (0.2, 0.5, 0.78, ("found,", "but no number yet")), (0.5, 1.0, 0.5, ("a number",))):
        rect(c, x(a), y, x(b), y + 1.35, mix("#BE123C", k), None, layer=FILL)
        for j, t in enumerate(said):
            words(c, (x(a) + x(b)) / 2, y + 0.67 + 0.24 * (len(said) - 1) - 0.48 * j, t)
    c.segment((x(0), y), (x(1), y), color=INK, width=1.2)
    for k in range(11):
        c.segment((x(k / 10), y), (x(k / 10), y - (0.16 if k % 5 == 0 or k == 2 else 0.09)), color=INK, width=0.8)
        if k in (0, 2, 5, 10):
            words(c, x(k / 10), y - 0.42, f"{k / 10:g}", size=FINE)
    words(c, x(0.5), 0.55, "mercury in water, ng/L")
    for v, name, side in ((0.2, "detection limit", "center"), (0.5, "reporting limit", "center")):
        c.segment((x(v), y), (x(v), y + 2.0), color=LINE, width=1.8)
        words(c, x(v), y + 2.35, rf"\textbf{{{name}}}", LINE, pos=side)


@figure("e2-13-three-views-trace", size=(FULL, 2.7), kind="three-views",
        alt="Three frames. What you see: a glass of clear water. What the particles do: a field full of blue dots for water with a single red dot. What the symbols say: found 0.9 micrograms per litre, reporting limit 0.5 micrograms per litre.")
def three_views(c):
    page(c, FULL, 2.7)
    for k, name in enumerate(("what you see", "what the particles do", "what the symbols say")):
        x0 = 0.3 + 4.4 * k
        words(c, x0 + 2.0, 6.35, rf"\textbf{{{name}}}")
        rect(c, x0, 0.8, x0 + 4.05, 5.9, "white", mix("#6B7280", 0.3), 0.9, layer=BACK)
    glass(c, 2.3, 1.5, 1.9, 3.3, 0.8, mix("#BAE6FD", 0.45))
    rng = np.random.default_rng(4)
    for i in range(15):
        for j in range(19):
            u, v = 4.96 + 0.253 * i + rng.uniform(-0.05, 0.05), 1.06 + 0.253 * j + rng.uniform(-0.05, 0.05)
            hit = (i, j) == (9, 11)
            c.point((u, v), color=STUFF if hit else mix(WATER, 0.45), r=3.2 if hit else 2.0)
    words(c, 11.1, 4.6, "$c =$ 0.9 µg/L", STUFF, size="large")
    words(c, 11.1, 3.3, "reporting limit", LINE)
    words(c, 11.1, 2.8, "0.5 µg/L", LINE)
    words(c, 6.73, 0.3, "the red dot is far too common: in truth one among many millions", GREY, size=FINE)


# ------------------------------------------------------------------------------------------------ the limit moves
@figure("e2-13-limit-of-two-rounds", size=(FULL, 2.6), kind="graph",
        alt="Three bars for the water works with PFOA among the same 4435. First round, limit 20 nanograms per litre: 115. Second round, limit 4: 785. Second round read again with the limit 20: 33.")
def two_rounds(c):
    page(c, FULL, 2.6)
    x = lambda n: 4.7 + 7.4 * n / 800
    for k, (name, limit, n, color) in enumerate((("first round", "limit 20 ng/L", FIRST, LINE), ("second round", "limit 4 ng/L", SECOND, VIOLET), ("second round", "read with limit 20 ng/L", AGAIN, LINE))):
        y = 5.0 - 1.45 * k
        words(c, 4.45, y + 0.24, rf"\textbf{{{name}}}", pos="left")
        words(c, 4.45, y - 0.24, limit, color, pos="left", size=FINE)
        rect(c, x(0), y - 0.42, x(n), y + 0.42, mix(color, 0.45), color, 1.0, layer=FILL)
        words(c, x(n) + 0.15, y, rf"\textbf{{{n}}}", color, pos="right")
    c.segment((x(0), 1.45), (x(0), 5.6), color=INK, width=1.0)
    c.path([(6.9, 5.0), (12.75, 5.0), (12.75, 2.1), (6.0, 2.1)], color=GREY, width=1.0, arrow="<->")
    words(c, 9.7, 2.45, "one ruler: these two can be compared", GREY)
    words(c, 6.73, 0.6, "water works with PFOA, out of the same 4435")


@figure("e2-13-what-to-write", size=(FULL, 2.7), kind="drawing",
        alt="A table of four readings in micrograms per litre. Minus 0.05 and 0.15 are left of the detection limit: write below 0.28, and do not write zero or 0.15. 0.38 lies between the two limits: write found, but below 0.5, and do not write 0.38. 0.92 lies above both: write 0.9, and do not write 0.9200.")
def what_to_write(c):
    page(c, FULL, 2.7)
    x = lambda v: 1.95 + 3.6 * (v + 0.1) / 1.1
    top, step = 5.35, 1.05
    heads = ((0.3, "reading"), (3.75, ""), (6.0, "what you write"), (10.6, "what you do not write"))
    for a, t in heads:
        words(c, a, 6.35, rf"\textbf{{{t}}}" if t else "", GREY, pos="right")
    rect(c, x(-0.1), 1.65, x(0.28), 5.85, mix("#BE123C", 0.94), None, layer=BACK)
    rect(c, x(0.28), 1.65, x(0.5), 5.85, mix("#BE123C", 0.8), None, layer=BACK)
    rect(c, x(0.5), 1.65, x(1.0), 5.85, mix("#BE123C", 0.58), None, layer=BACK)
    for v in (0.28, 0.5):
        c.segment((x(v), 1.65), (x(v), 5.85), color=LINE, width=1.4)
        words(c, x(v), 1.32, f"{v:g}", LINE, size=FINE)
    words(c, x(0), 1.32, "0", size=FINE)
    words(c, x(0.45), 0.8, "µg/L", size=FINE)
    said = ((-0.05, "$-$0.05", ("not detected,", "limit 0.28 µg/L"), "none in it"), (0.15, "0.15", ("not detected,", "limit 0.28 µg/L"), "0.15 µg/L"),
            (0.38, "0.38", ("found,", "below 0.5 µg/L"), "0.38 µg/L"), (0.92, "0.92", ("0.9 µg/L",), "0.9200 µg/L"))
    for k, (v, name, good, bad) in enumerate(said):
        y = top - step * k
        words(c, 0.45, y, name, pos="right")
        c.point((x(v), y), color=INVENTED, r=3.6, hollow=True)
        lines(c, 6.0, y + 0.22 * (len(good) - 1), good, 0.44)
        words(c, 10.6, y, bad, GREY, pos="right")
        w = 1.95 if k else 1.6
        c.segment((10.55, y - 0.02), (10.55 + w, y - 0.02), color="#DC2626", width=1.1)
        if k < 3:
            rule(c, 0.3, 13.1, y - step / 2, mix("#6B7280", 0.6))
    rule(c, 0.3, 13.1, 5.88, GREY, 0.8)


READINGS = (("P", (0.35, 0.46, 0.38, 0.42, 0.39)), ("Q", (0.78, 0.92, 0.85, 0.81, 0.89)), ("R", (0.02, 0.15, 0.09, 0.20, 0.04)))


@figure("e2-13-check-limit", size=(FULL, 2.8), kind="graph",
        alt="Five open dots for each of three samples, in micrograms per litre, with two lines at 0.28 and 0.5. Sample P lies from 0.35 to 0.46, between the lines. Q lies from 0.78 to 0.92, above both. R lies from 0.02 to 0.20, below both.")
def check_limit(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.4, 0.9, 10.2, 6.2), (0, 3), (0, 1.0))
    p.axes((), (0, 0.2, 0.4, 0.6, 0.8, 1.0), "", "reading, µg/L")
    for v, name in ((0.28, "detection limit"), (0.5, "reporting limit")):
        p.level(v, color=LINE, width=1.5)
        words(c, 10.35, p.at(0, v)[1], name, LINE, pos="right")
    for k, (name, values) in enumerate(READINGS):
        p.dots([k + 0.26 + 0.12 * j for j in range(5)], values, 3.4, INVENTED, hollow=True)
        words(c, p.at(k + 0.5, 0)[0], 0.5, rf"\textbf{{{name}}}")


# ------------------------------------------------------------------------------------------------ lists with gaps
@figure("e2-13-list-with-gaps", size=(FULL, 3.2), kind="graph",
        alt="Ten bottles on an axis from 0 to 8 micrograms per litre. Five are dots at 1.2, 2.1, 3.4, 5.0 and 7.9. Five are bands from 0 to 1. On the right three means: 1.96 with zeros, 2.21 with the half and 2.46 with the limit.")
def gaps(c):
    page(c, FULL, 3.2)
    p = Plot(c, (0.8, 1.15, 8.6, 7.1), (0, 8.4), (0, 10.4))
    p.axes(range(9), (), "µg/L", "")
    p.upright(1, 0, 10.2, LINE, 1.2)
    p.text(1.1, 10.3, "the limit", LINE, pos="right")
    values = (2.1, 3.4, None, 5.0, None, None, 1.2, None, 7.9, None)
    for k, v in enumerate(values):
        y = 9.4 - k
        rule(c, p.at(0, y)[0], p.at(8.4, y)[0], p.at(0, y)[1], mix("#6B7280", 0.8), 0.5)
        words(c, 0.6, p.at(0, y)[1], str(k + 1), GREY, pos="left", size=FINE)
        if v is None:
            below(c, p.at(0, y)[0], p.at(1, y)[0], p.at(0, y)[1], INVENTED, 0.26)
        else:
            p.dots((v,), (y,), 3.4, INVENTED, hollow=True)
            p.text(v + 0.2, y, f"{v}", pos="right", size=FINE)
    got = [v for v in values if v is not None]
    words(c, 11.05, 6.9, r"\textbf{the mean}")
    for k, (fill, name) in enumerate(((0, "with 0"), (0.5, "with the half"), (1, "with 1"))):
        m = (sum(got) + fill * (10 - len(got))) / 10
        y = 5.9 - 0.85 * k
        words(c, 11.3, y, name, pos="left")
        words(c, 11.6, y, rf"\textbf{{{m:.2f}}}", COMPUTED, pos="right")
    words(c, 11.05, 3.0, "The true mean lies")
    words(c, 11.05, 2.52, "from 1.96 to 2.46.")


def means():
    """For both rounds the part of the mean that was measured and the share of results below the limit."""
    out = []
    for name, limit in (("first-round", 20), ("second-round", 4)):
        got = rows(f"E2/two-rounds/extract/{name}.csv")
        n = sum(int(r["results"]) for r in got)
        hid = sum(int(r["results"]) for r in got if r["PFOA_ng_L"].startswith("below"))
        out.append((sum(float(r["PFOA_ng_L"]) * int(r["results"]) for r in got if not r["PFOA_ng_L"].startswith("below")) / n, hid / n, limit))
    return out


@figure("e2-13-trend-that-is-none", size=(FULL, 3.0), kind="graph",
        alt="Three pairs of columns for the mean of PFOA in the first and the second round, in nanograms per litre. With zero typed in: 0.44 and 0.62. With half the limit: 10.3 and 2.5. With the limit: 20.2 and 4.3. The dark measured part is about half a unit in all of them, and the rest was typed in.")
def trend(c):
    page(c, FULL, 3.0)
    p = Plot(c, (1.2, 1.55, 13.0, 6.7), (0, 9), (0, 22))
    p.axes((), (0, 5, 10, 15, 20), "", "mean, ng/L")
    for k, (fill, name, said) in enumerate(((0, "zero", "it rises"), (0.5, "half the limit", "it falls"), (1, "the limit", "it falls"))):
        x = 3 * k + 0.55
        for j, (real, hid, limit) in enumerate(means()):
            typed = fill * hid * limit
            a = x + j * 1.0
            rect(c, *p.at(a, 0), *p.at(a + 0.8, real), MEASURED, None, layer=FILL)
            if typed:
                rect(c, *p.at(a, real), *p.at(a + 0.8, real + typed), "white", INVENTED, 1.2, layer=FILL)
            p.text(a + 0.4, real + typed + 1.0, f"{real + typed:.2f}" if fill == 0 else f"{real + typed:.1f}")
            words(c, p.at(a + 0.4, 0)[0], 1.25, ("first", "second")[j], GREY, size=FINE)
        words(c, p.at(x + 0.9, 0)[0], 0.7, rf"typed in: \textbf{{{name}}}")
        words(c, p.at(x + 0.9, 0)[0], 0.25, said, LINE, size=FINE)
    rect(c, 1.6, 5.75, 1.95, 6.0, MEASURED, None, layer=FILL)
    words(c, 2.1, 5.88, "measured", pos="right", size=FINE)
    rect(c, 1.6, 5.15, 1.95, 5.4, "white", INVENTED, 1.2, layer=FILL)
    words(c, 2.1, 5.28, "typed in", pos="right", size=FINE)


@figure("e2-13-thirty-results", size=(FULL, 3.6), kind="graph",
        alt="Twelve rows for the places A to L on an axis from 0 to 10 nanograms per litre. The river places A, B and D have dots from 4.1 to 9.1, and B has two bands below 4. Of the nine well places five have only bands from 0 to 4, and the others have dots from 4.0 to 5.5. Below, the ranges of the mean: river 5.0 to 5.7, wells 1.6 to 4.2.")
def thirty(c):
    page(c, FULL, 3.6)
    data = rows("E2/two-rounds/extract/thirty.csv")
    p = Plot(c, (2.6, 1.15, 12.6, 8.5), (0, 10), (0, 15.2))
    p.axes(range(0, 11, 2), (), "PFOA, ng/L", "")
    p.upright(4, 2.9, 15.1, LINE, 1.2)
    p.text(4.1, 15.0, "the limit", LINE, pos="right", size=FINE)
    order = sorted({r["point"] for r in data}, key=lambda q: (next(r["water"] for r in data if r["point"] == q) != "river", q))
    color = {"river": WATER, "wells": "#92400E"}
    for k, q in enumerate(order):
        mine = [r for r in data if r["point"] == q]
        y = 14.3 - k * 0.92
        ink = color[mine[0]["water"]]
        words(c, 1.1, p.at(0, y)[1], rf"\textbf{{{q}}}", ink, size=FINE)
        words(c, 1.45, p.at(0, y)[1], mine[0]["water"], ink, pos="right", size=FINE)
        rule(c, p.at(0, y)[0], p.at(10, y)[0], p.at(0, y)[1], mix("#6B7280", 0.8), 0.5)
        hid = sum(r["PFOA_ng_L"].startswith("below") for r in mine)
        for j in range(hid):
            below(c, p.at(0, y)[0], p.at(4, y)[0], p.at(0, y)[1] + 0.13 * (j - (hid - 1) / 2), ink, 0.11, 0.55)
        for r in mine:
            if not r["PFOA_ng_L"].startswith("below"):
                p.dots((float(r["PFOA_ng_L"]),), (y,), 2.6, MEASURED)
    rule(c, 0.9, 12.6, p.at(0, 3.0)[1], GREY, 0.8)
    for k, water in enumerate(("river", "wells")):
        mine = [r["PFOA_ng_L"] for r in data if r["water"] == water]
        got = [float(v) for v in mine if not v.startswith("below")]
        a, b = sum(got) / len(mine), (sum(got) + 4 * (len(mine) - len(got))) / len(mine)
        y = 2.05 - 1.15 * k
        words(c, 2.4, p.at(0, y)[1], f"mean, {water}", color[water], pos="left", size=FINE)
        rect(c, p.at(a, 0)[0], p.at(0, y - 0.32)[1], p.at(b, 0)[0], p.at(0, y + 0.32)[1], mix(color[water], 0.3), color[water], 1.0, layer=FILL)
        p.text(b + 0.15, y, f"{a:.1f} to {b:.1f}", color[water], pos="right", size=FINE)


@figure("e2-13-error-nothing-there", size=(FULL, 3.0), kind="drawing",
        alt="In the middle a report: PFOA below 4 nanograms per litre. The left reader thinks of one glass with nothing in it. The right reader thinks of a row of five glasses, from no red dot up to four, as many as the limit allows, with a question mark.")
def nothing_there(c):
    page(c, FULL, 3.0)
    sheet(c, 4.6, 0.7, 7.5, 2.5, 0.25)
    words(c, 6.05, 1.95, "PFOA")
    words(c, 6.05, 1.35, r"\textbf{below 4 ng/L}")

    person(c, 3.0, 0.6, 1.0)
    person(c, 9.4, 0.6, 1.0)
    for x, w, y in ((3.0, 2.6, 5.2), (9.4, 6.9, 5.2)):
        c.rounded_rect(x - w / 2, y - 1.3, x + w / 2, y + 1.3, 0.35, fill="white", color=GREY, width=1.0, layer=FILL)
        for r, d in ((0.16, 1.55), (0.1, 1.95)):
            c.circle((x, y - d), r, fill="white", color=GREY, width=0.9)
    glass(c, 3.0, 4.35, 0.85, 1.3, 0.8)
    words(c, 3.0, 6.1, "none", size=FINE)
    for k in range(5):
        x = 6.75 + 1.22 * k
        glass(c, x, 4.35, 0.85, 1.3, 0.8)
        for u, v in spread(8, -0.24, 0.12, 0.24, 0.92, seed=k + 2, far=0.24)[:k]:
            c.point((x + u, 4.35 + v), color=STUFF, r=2.6)
        words(c, x, 6.1, ("none", "1", "2", "3", "almost 4")[k], size=FINE)
    words(c, 3.0, 7.05, r"\textbf{``There is nothing in it.''}", LINE)
    words(c, 9.4, 7.05, r"\textbf{``I do not know which glass.''}", "#15803D")
