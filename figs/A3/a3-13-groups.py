"""A3, Chapter 13, Sections 3 and 6: five groups and two bottles, clouds, sums and differences, and the rule of the horn."""

from _a3_13 import (
    ANALYTE,
    DISTURB,
    FULL,
    GAPS,
    GREY,
    INK,
    NARROW,
    ONE,
    RIGHT,
    SUMS,
    WRONG,
    A,
    B,
    Plot,
    cloud,
    figure,
    math,
    mean,
    model,
    np,
    page,
    stdev,
    table,
    tint,
    words,
)


@figure("a3-13-opening-five-groups", size=(FULL, 2.0), kind="graph",
        alt="One axis from 58 to 72 milligrams of quinine in a litre, with five dots for five groups of students: 62, 60, 65, 69 and 68. A question mark stands above the axis.")
def opening(c):
    page(c, FULL, 2.0)
    p = Plot(c, (0.8, 1.35, 12.7, 3.0), (58, 72), (0, 1))
    p.axes(range(58, 73, 2), (), "quinine in one bottle, mg/L", "", left=False)
    for k, v in enumerate(A):
        u = p.u(v)
        c.segment((u, 1.35), (u, 2.5), color=tint(ANALYTE, 0.5), width=1.0)
        c.circle((u, 2.5), 0.17, fill=ANALYTE, color=ANALYTE, width=0.6)
        words(c, u + {4: -0.25, 3: 0.25}.get(k, 0), 3.05, f"group {k + 1}", ANALYTE)
    c.segment((p.u(min(A)), 3.75), (p.u(max(A)), 3.75), color=INK, width=0.8, arrow="<->")
    words(c, p.u((min(A) + max(A)) / 2), 4.15, "one drink, 14 percent apart")
    words(c, 12.6, 4.15, r"\Large\textbf{?}", WRONG)
    assert round((max(A) / min(A) - 1) * 100) == 14


def square(c, p, ax, ay, slant=None, color=GREY):
    """The two means and the slanted line at 45 degrees through their crossing."""
    p.upright(ax, dash="solid", color=color)
    p.level(ay, dash="solid", color=color)
    lo = max(p.xs[0] - ax, p.ys[0] - ay)
    hi = min(p.xs[1] - ax, p.ys[1] - ay)
    p.points((ax + lo, ax + hi), (ay + lo, ay + hi), slant or DISTURB, 1.1, "dashed")


@figure("a3-13-two-bottles-one-chart", size=(FULL, 3.4), kind="graph",
        alt="A square chart. To the right goes the answer for drink A and upwards the answer for drink B, both from 58 to 72 milligrams in a litre. Two lines mark the means. Groups 4 and 5 lie at the top right and group 1 at the bottom left, near a slanted line. Group 2 lies at the left above the mean, far from the slanted line. Group 3 is near the middle.")
def two(c):
    page(c, FULL, 3.4)
    p = Plot(c, (1.6, 1.3, 8.2, 7.9), (58, 72), (58, 72))
    square(c, p, mean(A), mean(B))
    p.axes(range(58, 73, 2), range(58, 73, 2), "drink A, mg/L", "")
    words(c, 1.7, 8.3, "drink B, mg/L", pos="right")
    for k, (a, b) in enumerate(zip(A, B, strict=True)):
        x, y = p.at(a, b)
        c.circle((x, y), 0.14, fill=ANALYTE, color=ANALYTE, width=0.6)
        dx, dy = ((0.32, -0.05), (0, 0.35), (0.32, -0.05), (0.1, -0.35), (-0.32, 0.05))[k]
        words(c, x + dx, y + dy, str(k + 1), ANALYTE)
    x = 9.0
    for y, head, a, b, col in ((6.6, "along the slanted line", "high with both or low with both:", "the group brought it along", DISTURB),
                               (4.3, "across the slanted line", "high with one, low with the other:", "luck, or a slip", ANALYTE)):
        c.segment((x, y - 0.4), (x + 0.8, y + 0.4) if col == DISTURB else (x + 0.8, y - 0.4 - 0.0), color=col, width=0.01)
        d = ((x, y - 0.4), (x + 0.8, y + 0.4)) if col == DISTURB else ((x, y + 0.4), (x + 0.8, y - 0.4))
        c.segment(*d, color=col, width=1.6, arrow="<->")
        words(c, x + 1.05, y, head, col, pos="right")
        words(c, x, y - 0.8, a, pos="right", size="footnotesize")
        words(c, x, y - 1.2, b, pos="right", size="footnotesize")


SEEDS = ((3.2, 0.0, 0), (2.2, 2.3, 18), (0.8, 4.2, 27))


@figure("a3-13-clouds-round-and-long", size=(FULL, 2.35), kind="graph",
        alt="Three square charts with 40 dots each and a slanted line. On the left the dots make a round cloud. In the middle the cloud is somewhat longer along the slanted line. On the right the dots lie close to the slanted line in a long, thin cloud.")
def clouds(c):
    page(c, FULL, 2.35)
    for k, ((i, b, seed), head) in enumerate(zip(SEEDS, ("only luck inside a group", "both", "groups that differ"), strict=True)):
        x = 0.3 + 4.45 * k
        p = Plot(c, (x, 0.75, x + 3.95, 4.7), (51, 79), (51, 79))
        dots = cloud(40, i, b, seed)
        square(c, p, 65, 65)
        c.path([(x, 0.75), (x + 3.95, 0.75), (x + 3.95, 4.7), (x, 4.7)], closed=True, color=INK, width=0.7)
        p.dots([a for a, _ in dots], [q for _, q in dots], 1.7, ANALYTE)
        words(c, x + 1.97, 5.1, head)
        words(c, x + 1.97, 0.35, "sample 1", size="footnotesize")
        t, d = [a + q for a, q in dots], [a - q for a, q in dots]
        r = stdev(t) / stdev(d)
        assert (0.8 < r < 1.2, 1.4 < r < 2.2, r > 3.5)[k], (k, r)
    c.text((13.35, 5.65), "model", pos="left", color="mutedtext", gap=0)


@figure("a3-13-two-of-groups", size=(FULL, 2.6), kind="graph",
        alt="A table with five groups. The columns are drink A, drink B, their sum T and their difference D. The sums are 122.24, 125.75, 127.86, 134.87 and 134.78. The differences are 1.28, minus 5.29, 1.48, 2.69 and 0.36. The mean of the sums is 129.10 with a standard deviation of 5.60, the mean of the differences is 0.10 with a standard deviation of 3.13.")
def sums(c):
    page(c, FULL, 2.6)

    def f(v):
        return f"{v:.2f}" if v >= 0 else f"$-${-v:.2f}"

    rows = [["Group", "Drink A", "Drink B", "Sum T", "Difference D"]]
    rows += [[str(k + 1), f(a), f(b), (f(a + b), DISTURB), (f(a - b), ANALYTE)] for k, (a, b) in enumerate(zip(A, B, strict=True))]
    rows += [["mean", f(mean(A)), f(mean(B)), (f(mean(SUMS)), DISTURB), (f(mean(GAPS)), ANALYTE)],
             ["standard deviation", "", "", (rf"\textbf{{{stdev(SUMS):.2f}}}", DISTURB), (rf"\textbf{{{stdev(GAPS):.2f}}}", ANALYTE)]]
    table(c, 0.4, 6.4, (3.6, 2.1, 2.1, 2.3, 2.6), rows, h=0.74)
    c.segment((0.4, 6.4 - 6 * 0.74), (13.1, 6.4 - 6 * 0.74), color=INK, width=0.9)


def horwitz(share):
    """The rule of thumb for how far laboratories differ, in percent of the mean."""
    return 2 ** (1 - 0.5 * math.log10(share))


@figure("a3-13-rule-of-the-horn", size=(FULL, 2.9), kind="graph",
        alt="Two curves that open like a horn from left to right, while the mass fraction falls from one tenth to a billionth. At one tenth they lie 3 percent above and below the middle line, at a millionth 16 percent and at a billionth 45 percent. A dot at 65 millionths stands at 5 percent, inside the horn.")
def horn(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.7, 1.3, 12.9, 6.4), (1, 9), (-50, 50))
    x = np.linspace(1, 9, 200)
    y = [horwitz(10.0 ** -v) for v in x]
    assert (round(horwitz(65e-6), 1), round(horwitz(1e-6)), round(horwitz(1e-9))) == (8.5, 16, 45)
    c.polygon([p.at(a, b) for a, b in zip(x, y, strict=True)] + [p.at(a, -b) for a, b in zip(x[::-1], y[::-1], strict=True)], fill=tint(DISTURB, 0.88), color=None, layer=0)
    p.points(x, y, DISTURB, 1.6)
    p.points(x, [-v for v in y], DISTURB, 1.6)
    p.level(0, color=GREY)
    p.axes((), range(-40, 41, 20), "", "")
    words(c, 1.8, 6.85, "from the mean of all, percent", pos="right")
    for v, s in ((1, "10 percent"), (3, "1 g/kg"), (6, "1 mg/kg"), (9, r"1 µg/kg")):
        c.segment((p.u(v), 1.21), (p.u(v), 1.3), color=INK, width=0.6)
        words(c, p.u(v), 0.95, s, size="footnotesize")
    words(c, 7.3, 0.4, "share of the substance in the sample")
    at = -math.log10(65e-6)
    share = 100 * ONE / 64.6
    assert round(share) == 5
    u = p.u(at)
    c.segment((u, p.v(-share)), (u, p.v(share)), color=RIGHT, width=2.4)
    for s in (-1, 1):
        c.circle((u, p.v(s * share)), 0.11, fill=RIGHT, color=RIGHT, width=0.6)
    words(c, u - 0.1, p.v(29), "one group,", RIGHT)
    words(c, u - 0.1, p.v(29) - 0.42, "5 percent", RIGHT)
    words(c, p.u(7.2), p.v(41), "different laboratories", DISTURB)


CHECKS = ((3.4, 0.6, 1), (0.6, 3.6, 1))


@figure("a3-13-check-read-the-chart", size=(FULL, 2.85), kind="graph",
        alt="Two square charts with twelve dots each, a cross of the two means and a slanted line. On the left the dots are strewn widely in all four fields. On the right eleven dots lie close to the slanted line, from far down to far up, and one dot in a ring lies far to the right of the line, at the height of the mean.")
def check(c):
    page(c, FULL, 2.85)
    for k, (i, b, seed) in enumerate(CHECKS):
        x = 1.2 + 6.7 * k
        p = Plot(c, (x, 1.1, x + 5.2, 6.3), (54, 76), (54, 76))
        dots = cloud(12 - k, i, b, seed)
        if k:
            dots.append((72.6, 65.2))
        square(c, p, mean([a for a, _ in dots]), mean([q for _, q in dots]))
        p.axes((), (), "sample 1", "")
        c.path([(x, 1.1), (x + 5.2, 1.1), (x + 5.2, 6.3), (x, 6.3)], closed=True, color=INK, width=0.7)
        p.dots([a for a, _ in dots], [q for _, q in dots], 2.6, ANALYTE)
        words(c, x + 2.6, 6.75, f"trial {k + 1}")
        words(c, x - 0.15, 3.7, "2", pos="left") if k > 5 else None
        if k:
            c.circle(p.at(*dots[-1]), 0.3, color=WRONG, width=1.6)
            t, d = [a + q for a, q in dots[:-1]], [a - q for a, q in dots[:-1]]
            assert stdev(t) > 4 * stdev(d)
        else:
            t, d = [a + q for a, q in dots], [a - q for a, q in dots]
            assert 0.75 < stdev(t) / stdev(d) < 1.3, stdev(t) / stdev(d)
    c.text((1.2, 6.75), r"\strut sample 2", pos="right", gap=0)
    model(c, 13.3, 0.35, "models")


@figure("a3-13-lab-chart-of-two", size=(NARROW, 3.5), kind="graph",
        alt="An empty square chart with squared paper. Both axes go from 58 to 72 milligrams in a litre, to the right for drink A and upwards for drink B.")
def empty(c):
    page(c, NARROW, 3.5)
    x0, y0, w = 2.6, 1.25, 7.0
    p = Plot(c, (x0, y0, x0 + w, y0 + w), (58, 72), (58, 72))
    for k in range(29):
        u = x0 + w * k / 28
        v = y0 + w * k / 28
        wide = 0.8 if k % 4 == 0 else 0.35
        c.segment((u, y0), (u, y0 + w), color=tint(GREY, 0.55 if k % 4 == 0 else 0.75), width=wide, layer=0)
        c.segment((x0, v), (x0 + w, v), color=tint(GREY, 0.55 if k % 4 == 0 else 0.75), width=wide, layer=0)
    p.axes(range(58, 73, 2), range(58, 73, 2), "drink A, mg/L", "")
    words(c, x0 + 0.1, y0 + w + 0.32, "drink B, mg/L", pos="right")
