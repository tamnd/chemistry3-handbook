"""P10, Chapter 8: a step that cleans, many steps, and a daughter that grows back."""

from _p10_inv import BLUE, FILL, FULL, GREEN, GREY, HOT, INK, VIOLET, Plot, bold, dot, figure, logs, math, np, page, ring, spread, words

COLOURS = "real"
DYE = {"blue": "#1D4ED8", "yellow": "#E0B000"}
LINES = ((0.1, HOT, "10 percent stay"), (0.03, VIOLET, "3 percent stay"), (0.01, BLUE, "1 percent stays"))


@figure("p10-08-share-that-goes-over", size=(FULL, 3.2), aspect="auto", kind="particles",
        alt="A square jar with two liquids that do not mix. Before the shaking 100 blue and 100 yellow dots lie in the lower one. After it 90 blue dots and 1 yellow dot are in the upper liquid, and 10 blue and 99 yellow dots are in the lower one.")
def over(c):
    """P10, Chapter 8, fig:inv-goes-over."""
    page(c, FULL, 3.2)
    rng = np.random.default_rng(12)
    x0, w = 0.3, 4.3
    for k, (head, top, low) in enumerate((("before", (0, 0), (100, 100)), ("after", (90, 1), (10, 99)))):
        x = x0 + 5.0 * k
        c.polygon([(x, 0.4), (x + w, 0.4), (x + w, 3.8), (x, 3.8)], fill="#EDF5FB", color=None, layer=FILL)
        c.polygon([(x, 3.8), (x + w, 3.8), (x + w, 6.9), (x, 6.9)], fill="#F4F1EA", color=None, layer=FILL)
        c.segment((x, 3.8), (x + w, 3.8), color=INK, width=1.0)
        c.path([(x, 7.3), (x, 0.4), (x + w, 0.4), (x + w, 7.3)], color=INK, width=1.6)
        words(c, x + w / 2, 7.7, bold(head))
        for (blue, yellow), y0, y1 in ((top, 3.8, 6.9), (low, 0.4, 3.8)):
            n = blue + yellow
            if not n:
                continue
            at = spread(rng, (x + 0.14, y0 + 0.14, x + w - 0.14, y1 - 0.14), n, 0.19 if n > 150 else 0.24, tries=200000)
            for j, p in enumerate(at):
                c.circle(p, 0.075, fill=DYE["blue" if j < blue else "yellow"], color=INK, width=0.3)
    c.arrow((4.72, 3.8), (5.18, 3.8), color=GREY, width=1.6)
    for y, rows in ((5.8, (("second liquid", INK), ("90 blue", DYE["blue"]), ("1 yellow", "#8A6D00"))), (2.5, (("water", INK), ("10 blue", DYE["blue"]), ("99 yellow", "#8A6D00")))):
        for j, (s, hue) in enumerate(rows):
            words(c, 9.95, y - 0.55 * j, s if j else bold(s), color=hue, pos="right")


def steps(c, height, lines, low, xlabel="steps", hollow=False, labels=True, n=5):
    page(c, FULL, height)
    f = Plot(c, (1.6, 1.3, 9.9 if labels else 13.0, 2.54 * height - 0.75), (-0.25, n + 0.25), (low, 0))
    for e in range(low, 1, 2 if low < -8 else 1):
        c.segment(f.at(-0.25, e), f.at(n + 0.25, e), color="#E5E7EB", width=0.6, layer=0)
    f.axes(xticks=range(n + 1), xlabel=xlabel, ylabel="share of the companion that is left")
    logs(f, range(low, 1, 2 if low < -8 else 1))
    for x, hue, name in lines:
        ys = [k * math.log10(x) for k in range(n + 1)]
        f.points(range(n + 1), ys, color=hue, width=1.1, dash="dashed" if hollow else "solid")
        for k, y in enumerate(ys):
            (ring if hollow else dot)(c, *f.at(k, y), color=hue)
        if labels:
            words(c, f.at(n, 0)[0] + 0.45, f.at(n, ys[-1])[1], name, pos="right", color=hue)
    return f


@figure("p10-08-again-and-again", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Share of the companion that is left against the number of steps from 0 to 5, on a scale of powers of ten. Three straight rows of dots go down from 1. With 10 percent in each step ten to the minus 5 is left after five steps, with 3 percent about 2 times ten to the minus 8, with 1 percent ten to the minus 10.")
def again(c):
    """P10, Chapter 8, fig:inv-again."""
    assert 2.4e-8 < 0.03**5 < 2.5e-8
    steps(c, 3.0, LINES, -10)


@figure("p10-08-check-how-many-steps", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Share of the companion that is left against the number of steps from 0 to 5, on a scale of powers of ten from 1 to ten to the minus 6. Open rings of way A lie at one tenth after one step and lose a factor of ten in each step. Open rings of way B lie at one hundredth after one step and lose a factor of a hundred in each step, to ten to the minus 6 after three.")
def many(c):
    """P10, Chapter 8, fig:inv-check-steps."""
    page(c, FULL, 2.8)
    f = Plot(c, (1.6, 1.3, 13.0, 6.35), (-0.25, 5.25), (-6, 0))
    for e in range(-6, 1):
        c.segment(f.at(-0.25, e), f.at(5.25, e), color="#E5E7EB", width=0.6, layer=0)
    f.axes(xticks=range(6), xlabel="steps", ylabel="share of the companion that is left")
    logs(f, range(-6, 1))
    for x, last, hue, name, at in ((0.1, 5, HOT, "way A", (3.0, -2.55)), (0.01, 3, BLUE, "way B", (1.35, -3.6))):
        ks = range(last + 1)
        ys = [k * math.log10(x) for k in ks]
        f.points(ks, ys, color=hue, width=1.0, dash="dashed")
        for k, y in zip(ks, ys, strict=True):
            ring(c, *f.at(k, y), color=hue)
        f.text(*at, bold(name), color=hue)


@figure("p10-08-clean-against-lost", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two rows of squares for the start and after one, two and three steps. The area of a square is the share that is left. Upper row, the wanted nuclide: 100, 90, 81 and 73 percent, nearly the same size. Lower row, the companion: 1, then a hundredth, a ten thousandth and a millionth; the second square is small, the third is a point, and the fourth cannot be seen.")
def lost(c):
    """P10, Chapter 8, fig:inv-clean-lost."""
    page(c, FULL, 2.6)
    big = 1.8
    for k in range(4):
        x = 4.0 + 2.75 * k
        words(c, x, 6.3, bold(("start", "1 step", "2 steps", "3 steps")[k]))
        for y, share, hue, text in ((4.75, 0.9**k, GREEN, ("100 \\%", "90 \\%", "81 \\%", "73 \\%")[k]), (1.75, 0.01**k, HOT, ("1", "$10^{-2}$", "$10^{-4}$", "$10^{-6}$")[k])):
            s = big * math.sqrt(share) / 2
            c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], fill=hue, color=None, layer=FILL)
            words(c, x, y - 1.25, text)
    assert round(100 * 0.9**3) == 73
    for y, a, b, hue in ((4.75, "the wanted", "nuclide", GREEN), (1.75, "the", "companion", HOT)):
        words(c, 0.2, y + 0.25, bold(a), pos="right", color=hue)
        words(c, 0.2, y - 0.22, bold(b), pos="right", color=hue)
    c.segment((0.2, 3.05), (13.2, 3.05), color="#D1D5DB", width=0.8)


@figure("p10-08-lanthanum-grows-back", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Activity against time from 0 to 20 days, computed. Full discs for barium-140 fall from 1 to 0.34. Open discs for lanthanum-140 start at 0, reach 0.33 after one day and 0.53 after two, meet the full ones after 5.7 days at 0.74, and then lie a little above them, 0.65 after ten days.")
def lanthanum(c):
    """P10, Chapter 8, fig:inv-lanthanum."""
    a, b = math.log(2) / 12.751, math.log(2) / 1.67858

    def mother(t):
        return np.exp(-a * np.asarray(t, float))

    def daughter(t):
        return b / (b - a) * (np.exp(-a * np.asarray(t, float)) - np.exp(-b * np.asarray(t, float)))

    for t, v in ((1, 0.329), (2, 0.529), (3, 0.645), (10, 0.650)):
        assert abs(daughter(t) - v) < 6e-4, (t, daughter(t))
    top = math.log(b / a) / (b - a)
    assert round(top, 2) == 5.65 and abs(daughter(top) - mother(top)) < 1e-9 and round(float(mother(top)), 3) == 0.735
    page(c, FULL, 3.1)
    f = Plot(c, (1.3, 1.3, 13.0, 7.1), (0, 20), (0, 1))
    f.axes(xticks=range(0, 21, 2), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xlabel="days after the cleaning", ylabel="activity, first activity of the barium = 1")
    f.curve(mother, color=BLUE, width=0.9)
    f.curve(daughter, color=BLUE, width=0.9)
    c.segment(f.at(top, 0), f.at(top, float(mother(top))), color=GREY, width=0.9)
    for t in range(0, 21):
        ring(c, *f.at(t, float(daughter(t))), color=BLUE)
        dot(c, *f.at(t, float(mother(t))), color=BLUE)
    f.text(2.6, 0.91, "barium-140, the mother", pos="right")
    f.text(1.75, 0.42, "lanthanum-140,", pos="right")
    f.text(1.75, 0.34, "the daughter", pos="right")
    f.text(top + 0.2, 0.07, "5.7 days", pos="right", color=GREY)
    f.text(19.9, 0.985, "computed, both give beta rays", pos="left", color=GREY)


@figure("p10-08-problem-lost-activity", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Counts per minute against time from 0 to 72 hours, on a scale with factors of ten. Open rings, the whole bottle: 1000, 950, 902, 814, 662, 538, 438 and 290. Full discs, the water: 1000, 801, 664, 498, 347, 272, 220 and 145. The hours are 0, 3, 6, 12, 24, 36, 48 and 72.")
def lost_activity(c):
    """P10, Chapter 8, fig:inv-problem-activity."""
    hours = (0, 3, 6, 12, 24, 36, 48, 72)
    whole = (1000, 950, 902, 814, 662, 538, 438, 290)
    wet = (1000, 801, 664, 498, 347, 272, 220, 145)
    page(c, FULL, 3.4)
    f = Plot(c, (1.6, 1.3, 13.0, 7.9), (0, 76), (2, 3.05))
    for v in range(100, 1001, 100):
        y = f.at(0, math.log10(v))[1]
        c.segment((1.6, y), (13.0, y), color="#D1D5DB" if v in (100, 1000) else "#E5E7EB", width=0.6, layer=0)
        if v in (100, 200, 300, 500, 1000):
            words(c, 1.45, y, str(v), pos="left", size="footnotesize", tick=True)
    for t in range(0, 73, 12):
        u = f.at(t, 0)[0]
        c.segment((u, 1.3), (u, 7.9), color="#E5E7EB", width=0.6, layer=0)
    f.axes(xticks=range(0, 73, 12), xlabel="time, h", ylabel="counts per minute")
    for t, a, b in zip(hours, whole, wet, strict=True):
        ring(c, *f.at(t, math.log10(a)), color=INK, r=0.13)
        dot(c, *f.at(t, math.log10(b)), color=INK, r=0.13)
    f.text(38, 2.83, "the whole bottle", pos="right")
    f.text(26, 2.40, "the water in it", pos="left")
