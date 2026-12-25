"""A3, Chapter 13, Section 2: three doors, the morning test, a column that gets old, five mornings, and the check."""

from _a3_13 import (
    ANALYTE,
    DISTURB,
    FULL,
    GREY,
    INK,
    NARROW,
    PART,
    RIGHT,
    WRONG,
    Plot,
    card,
    cross,
    figure,
    hook,
    math,
    mean,
    model,
    np,
    page,
    random,
    rect,
    stdev,
    table,
    tint,
    words,
)


@figure("a3-13-first-day", size=(FULL, 2.6), kind="drawing",
        alt="A box with a machine at the left, and three doors to its right, one after the other. Over the doors stand three questions: is it here, does it run, does it do our work. Under them stand the names installation, operation and performance qualification, and an example for each.")
def doors(c):
    page(c, FULL, 2.6)
    ink = PART["detector"]
    c.segment((0.2, 1.95), (13.3, 1.95), color=INK, width=1.0)
    c.rounded_rect(0.35, 1.95, 2.15, 3.3, 0.08, color=ink, width=1.3, fill=tint(ink, 0.8))
    rect(c, 0.6, 2.55, 1.45, 3.05, "white", ink)
    c.path([(0.65, 2.65), (0.9, 2.65), (1.0, 2.95), (1.1, 2.65), (1.4, 2.65)], color=ink, width=1.0)
    c.circle((1.8, 2.8), 0.11, fill="white", color=ink, width=1.0)
    words(c, 1.25, 1.5, "the machine")
    for k, (q, name, eg) in enumerate((("Is it here?", "installation", "place, parts, papers"), ("Does it run?", "operation", "10 g of water in 10 min"), ("Does it do our work?", "performance", "our samples, each day"))):
        x = 4.35 + 3.75 * k
        c.arrow((x - 1.75, 2.75), (x - 0.75, 2.75), color=INK, width=1.1)
        c.polygon([(x - 0.6, 1.95), (x + 0.6, 1.95), (x + 0.6, 4.35), (x - 0.6, 4.35)], color=INK, width=1.6, fill="white")
        c.polygon([(x - 0.6, 1.95), (x + 0.25, 1.72), (x + 0.25, 4.1), (x - 0.6, 4.35)], color=INK, width=1.2, fill=tint("#A16207", 0.65))
        c.circle((x + 0.1, 2.95), 0.05, fill=INK, color=INK, width=0.5)
        words(c, x, 5.85, rf"\textbf{{{k + 1}}}", RIGHT)
        words(c, x, 5.2, q, RIGHT)
        words(c, x, 1.2, name)
        words(c, x, 0.55, eg, "mutedtext", size="footnotesize")


def peak(t, top=3.40, half=0.160, a=0.15, b=0.24):
    """A peak with this width at half of its height, and the parts a and b of its width at a twentieth of the height. Each side
    is exp(-(d/w)^n), with the two halves of the half width in the same ratio as a and b were in a mild tail."""
    left, right = half * 0.44, half * 0.56
    out = []
    for v in np.atleast_1d(t):
        d, h, e = (top - v, left, a) if v < top else (v - top, right, b)
        n = math.log(math.log(20) / math.log(2)) / math.log(e / h)
        out.append(math.exp(-math.log(2) * (d / h) ** n) if d > 0 else 1.0)
    return np.array(out)


@figure("a3-13-morning-test", size=(FULL, 3.0), kind="graph",
        alt="A peak of a chromatogram with its top at 3.40 minutes. An arrow at half of the height marks the width of 0.160 minutes. Near the foot, at a twentieth of the height, the width has two parts, a of 0.15 and b of 0.24 minutes. Four cards at the right say: time 3.40 minutes, plates 2,502, tail 1.3, areas of six injections.")
def morning(c):
    page(c, FULL, 3.0)
    p = Plot(c, (0.9, 1.3, 8.0, 6.7), (3.0, 3.9), (0, 1.08))
    t = np.linspace(3.0, 3.9, 700)
    y = peak(t)
    p.points(t, y, ANALYTE, 1.8)
    above = t[y >= 0.5]
    foot = t[y >= 0.05]
    assert abs(above[-1] - above[0] - 0.160) < 0.003
    assert abs(foot[-1] - foot[0] - 0.39) < 0.004
    assert round(5.54 * (3.40 / 0.160) ** 2) == 2502 and round((0.15 + 0.24) / 0.30, 1) == 1.3
    p.axes((3.0, 3.2, 3.4, 3.6, 3.8), (), "time, min", "", fx=lambda v: f"{v:.1f}")
    words(c, 0.95, 7.05, "signal", pos="right")
    a, b = p.at(3.40 - 0.0704, 0.5), p.at(3.40 + 0.0896, 0.5)
    c.segment(a, b, color=DISTURB, width=1.4, arrow="<->")
    words(c, b[0] + 0.15, b[1], "0.160 min", DISTURB, pos="right")
    p.upright(3.40, 0, 1.0)
    h = p.v(0.05)
    for u0, u1, s in ((3.25, 3.40, "a"), (3.40, 3.64, "b")):
        c.segment((p.u(u0), h), (p.u(u1), h), color=RIGHT, width=1.4, arrow="<->")
        words(c, (p.u(u0) + p.u(u1)) / 2, h + 0.36, f"${s}$", RIGHT)
    for k, (head, said, col) in enumerate((("time", "3.40 min", ANALYTE), ("plates", "2,502", DISTURB), ("tail", r"$(a+b)/2a = 1.3$", RIGHT), ("areas", "six injections", GREY))):
        y1 = 6.75 - 1.4 * k
        card(c, 8.7, y1 - 1.15, 13.2, y1, col, tint(col, 0.93))
        words(c, 8.95, y1 - 0.38, rf"\textbf{{{head}}}", col, pos="right")
        words(c, 8.95, y1 - 0.83, said, pos="right")
    model(c, 7.9, 6.95)


@figure("a3-13-column-gets-old", size=(FULL, 3.1), kind="graph",
        alt="Two charts, one above the other, for 40 mornings. The plates fall from about 9,000 to about 5,500 and stay above the dashed limit of 5,000. The tail grows from 1.1, slowly at first and then faster, and crosses the dashed limit of 2 on the morning 35.")
def old(c):
    page(c, FULL, 3.1)
    rng = random.Random(13)
    d = list(range(1, 41))
    plates = [9000 - 88 * (k - 1) + rng.gauss(0, 130) for k in d]
    tail = [1.1 + 0.9 * ((k - 1) / 33.6) ** 2.2 + rng.gauss(0, 0.018) for k in d]
    assert next(k for k, v in zip(d, tail, strict=True) if v > 2) == 35
    assert all(v > 2 for v in tail[34:]) and min(plates) > 5000
    p = Plot(c, (1.7, 4.6, 13.0, 7.0), (0, 41), (4000, 10000))
    p.axes((), (4000, 7000, 10000), "", "", fy="{:,.0f}")
    words(c, 1.8, 7.4, "plates", ANALYTE, pos="right")
    p.level(5000, color=WRONG)
    p.dots(d, plates, 1.7, ANALYTE)
    q = Plot(c, (1.7, 1.3, 13.0, 3.7), (0, 41), (1.0, 2.6))
    q.axes(range(0, 41, 5), (1.0, 1.5, 2.0, 2.5), "morning", "", fy="{:.1f}")
    words(c, 1.8, 4.05, "tail", DISTURB, pos="right")
    q.level(2, color=WRONG)
    q.dots(d, tail, 1.7, DISTURB)
    u, v = q.at(35, tail[34])
    c.circle((u, v), 0.2, color=WRONG, width=1.4)
    words(c, u - 0.45, v + 0.35, "morning 35", WRONG, pos="left")
    model(c, 13.0, 7.4)


@figure("a3-13-may-it-work-today", size=(FULL, 2.6), kind="graph",
        alt="A table of five mornings with time, plates, tail, scatter of the areas and a decision. Limits: 3.30 to 3.50 minutes, at least 2,000 plates, tail at most 2, areas at most 2 percent. Monday 3.40, 2,502, 1.3, 0.8: yes. Tuesday 3.41, 2,480, 1.3, 0.7: yes. Wednesday 3.62, 2,510, 1.3, 0.9: no, the flow. Thursday 3.40, 2,470, 1.3, 3.1: no, the injection. Friday 3.39, 1,760, 2.2, 0.9: no, the column.")
def five_days(c):
    page(c, FULL, 2.6)
    days = (("Monday", 3.40, 2502, 1.3, 0.8, "yes"), ("Tuesday", 3.41, 2480, 1.3, 0.7, "yes"), ("Wednesday", 3.62, 2510, 1.3, 0.9, "no: the flow"),
            ("Thursday", 3.40, 2470, 1.3, 3.1, "no: the needle"), ("Friday", 3.39, 1760, 2.2, 0.9, "no: the column"))
    rows = [["", "time, min", "plates", "tail", "areas, \\%", "May it work?"], [("limits", GREY), ("3.30 to 3.50", GREY), (r"$\ge$ 2,000", GREY), (r"$\le$ 2", GREY), (r"$\le$ 2", GREY), ""]]
    for d, t, n, s, a, say in days:
        bad = (not 3.30 <= t <= 3.50, n < 2000, s > 2, a > 2)
        assert any(bad) == say.startswith("no")
        rows.append([d, *((rf"\textbf{{{v}}}" if b else v, WRONG if b else INK) for v, b in zip((f"{t:.2f}", f"{n:,}", f"{s:.1f}", f"{a:.1f}"), bad, strict=True)), (say, WRONG if any(bad) else RIGHT)])
    at = table(c, 0.2, 6.35, (2.1, 2.3, 1.9, 1.4, 1.8, 3.5), rows, h=0.86, left=(0,))
    for y, day in zip(at[2:], days, strict=True):
        if day[5] == "yes":
            hook(c, 12.9, y, 0.17)
        else:
            cross(c, 12.98, y, 0.14)


AREAS = (98.6, 104.1, 96.2, 101.9, 95.4, 103.8)


@figure("a3-13-check-may-it-work", size=(FULL, 2.9), kind="graph",
        alt="Four small charts with six injections each. The time stays at 3.40 minutes, between its limits of 3.30 and 3.50. The plates stay near 2,480, above the limit of 2,000. The tail stays near 1.3, under the limit of 2. The areas jump up and down between 95 and 104, and beside them stands: limit, scatter 2.")
def check(c):
    page(c, FULL, 2.9)
    assert abs(mean(AREAS) - 100) < 1e-9 and round(stdev(AREAS), 1) == 3.8
    n = range(1, 7)
    for k, (head, ys, lim, vals, ticks, form) in enumerate((
            ("time, min", (3.2, 3.6), (3.3, 3.5), (3.40, 3.41, 3.40, 3.39, 3.40, 3.41), (3.2, 3.4, 3.6), "{:.1f}"),
            ("plates", (1500, 3000), (2000,), (2490, 2470, 2510, 2480, 2460, 2500), (1500, 2000, 2500, 3000), "{:,.0f}"),
            ("tail", (1.0, 2.4), (2.0,), (1.3, 1.31, 1.29, 1.3, 1.32, 1.3), (1.0, 1.5, 2.0), "{:.1f}"),
            ("areas, mean = 100", (92, 108), (), AREAS, (92, 96, 100, 104, 108), "{:.0f}"))):
        x, y = 1.5 + 6.7 * (k % 2), 4.35 - 3.35 * (k // 2)
        p = Plot(c, (x, y, x + 4.95, y + 2.05), (0.4, 6.6), ys)
        for v in lim:
            p.level(v, color=WRONG)
        p.axes((), ticks, "", "", fy=form)
        for j in n:
            c.segment((p.u(j), y - 0.07), (p.u(j), y), color=INK, width=0.6)
        p.dots(n, vals, 2.4, ANALYTE)
        words(c, x + 0.05, y + 2.38, head, pos="right")
    words(c, 13.1, 3.38, "limit: scatter 2", WRONG, pos="left")
    words(c, 1.5 + 2.47, 0.55, "six injections")
    words(c, 8.2 + 2.47, 0.55, "six injections")
    model(c, 13.3, 7.1)


@figure("a3-13-problem-new-column", size=(NARROW, 2.7), kind="graph",
        alt="The plates of two columns on 15 mornings. Column P begins at 9,000 and falls slowly to 8,160. Column Q begins at 12,000 and falls faster, to 7,800. A dashed line marks the demand of 6,000 plates.")
def problem(c):
    page(c, NARROW, 2.7)
    p = Plot(c, (1.7, 1.25, 11.6, 6.0), (0, 16), (5000, 12500))
    rng = random.Random(7)
    d = list(range(1, 16))
    for a, step, col, name, s in ((9000, 60, ANALYTE, "P", -1), (12000, 300, DISTURB, "Q", 1)):
        v = [a - step * (k - 1) + (rng.gauss(0, 60) if 1 < k < 15 else 0) for k in d]
        assert v[0] == a and v[-1] == a - 14 * step
        p.points(d, v, tint(col, 0.5), 0.8)
        p.dots(d, v, 2.2, col)
        words(c, p.u(3), p.v(v[2]) + s * 0.4, name, col)
    p.level(6000, color=WRONG)
    words(c, p.u(8), p.v(6000) - 0.3, "demand", WRONG)
    p.axes(range(1, 16, 2), range(6000, 12001, 1000), "morning", "", fy="{:,.0f}")
    words(c, 1.8, 6.35, "plates", pos="right")
    model(c, 11.8, 6.35)
