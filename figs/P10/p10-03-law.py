"""P10, Chapter 3: the law of decay as a graph. The ten games come from data/P10/chain-model, all other curves from the law. All numbers of the
problems are invented."""

from _p10_clk import FILL, FULL, GREY, INK, MARK, MOTHER, Plot, comma, figure, left, math, np, page, table, tint, words

HOUR = {"A": (1000, 12), "B": (400, 48), "C": (1600, 4)}                  # atoms at the start and half-life in hours


def log(y):
    return np.log10(np.asarray(y, float))


def powers(k):
    """The tick of a logarithm: 10, 100, 1000 ..."""
    return comma(10**k)


@figure("p10-03-thousand-dice", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The dice that are left, from 0 to 1000, against the number of throws from 0 to 20. Ten thin lines fall together from 1000 to near 26. A dark line, the mean, lies in the middle of them. After 10 throws it is at 162.")
def thousand_dice(c):
    """P10, Chapter 3, fig:clk-thousand-dice. The moving form is interactive/thousand-dice."""
    page(c, FULL, 3.0)
    f = Plot(c, (1.5, 1.3, 13.1, 6.8), (0, 20), (0, 1000))
    f.axes(xticks=range(0, 21, 2), yticks=(0, 200, 400, 600, 800, 1000), xlabel="number of throws", ylabel="dice that are left")
    rows = [r for r in table("chain-model", "ten-games-of-1000.csv") if int(r["round"]) <= 20]
    x = [int(r["round"]) for r in rows]
    for g in range(1, 11):
        f.points(x, [int(r[f"game_{g}"]) for r in rows], color="#7FB3B3", width=0.8)
    f.points(np.linspace(0, 20, 200), 1000 * (5 / 6) ** np.linspace(0, 20, 200), color=INK, width=1.5)
    f.level(500, 0, math.log(0.5) / math.log(5 / 6))
    f.upright(math.log(0.5) / math.log(5 / 6), 0, 500)
    f.text(4.1, 540, "half after 3.8 throws", pos="right")
    f.text(12.2, 760, "dark: the mean", pos="right")
    f.text(12.2, 675, "pale: ten games, simulated", pos="right", color="#2F7D7D")


@figure("p10-03-half-and-half-again", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A falling curve over four steps of one half-life each. Bars at 0, 1, 2, 3 and 4 half-lives have the heights 1, one half, one quarter, one eighth and one sixteenth.")
def half_again(c):
    """P10, Chapter 3, fig:clk-half-again."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.4, 1.3, 12.9, 6.0), (0, 4.4), (0, 1.0))
    f.axes(xticks=range(5), yticks=(0, 0.25, 0.5, 1), xlabel="time in half-lives", ylabel="share of the atoms that is left")
    for k, name in enumerate(("1", "1/2", "1/4", "1/8", "1/16")):
        y = 0.5**k
        (x0, y0), (x1, y1) = f.at(k, 0), f.at(k, y)
        c.polygon([(x0 - 0.13, y0), (x0 + 0.13, y0), (x0 + 0.13, y1), (x0 - 0.13, y1)], fill=tint(MOTHER, 0.6), color=None, layer=FILL)
        if k:
            words(c, x1 + 0.28, y1 + 0.24, "\\textbf{" + name + "}", pos="right")
        if k < 4:
            f.level(y, k, k + 1)
            f.c.arrow(f.at(k + 1, y), f.at(k + 1, y / 2 + 0.012), color=GREY, width=1.2)
    f.curve(lambda t: left(t, 1), 0, 4.4, color=MOTHER, width=2.2)


@figure("p10-03-mean-life-and-half-life", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The share of radon that is left against the time from 0 to 20 days. The curve is at 0.5 after 3.82 days and at 0.37 after 5.51 days. A pale rectangle reaches from 0 to 5.51 days and up to 1.")
def mean_and_half(c):
    """P10, Chapter 3, fig:clk-mean-and-half."""
    page(c, FULL, 2.9)
    h = 3.8222
    tau = h / math.log(2)
    f = Plot(c, (1.4, 1.3, 13.0, 6.4), (0, 20), (0, 1.0))
    f.axes(xticks=(0, 5, 10, 15, 20), yticks=(0, 0.5, 1), xlabel="time, days", ylabel="share of the radon-222 that is left")
    c.polygon([f.at(0, 0), f.at(tau, 0), f.at(tau, 1), f.at(0, 1)], fill=tint("#B45309", 0.82), color="#B45309", width=1.0, layer=FILL)
    f.curve(lambda t: left(t, h), color=MOTHER, width=2.2)
    f.level(0.5, 0, h, color=INK)
    f.upright(h, 0, 0.5, color=INK)
    for x, y in ((h, 0.5), (tau, math.exp(-1))):
        c.circle(f.at(x, y), 0.08, color=MOTHER, fill=MOTHER, layer=MARK)
    f.text(7.2, 0.62, "half-life 3.82 days: 50 percent is left", pos="right")
    c.segment(f.at(7.1, 0.62), f.at(h + 0.2, 0.505), color=GREY, width=0.8)
    f.text(7.2, 0.44, "mean life 5.51 days: 37 percent is left", pos="right", color="#92400E")
    c.segment(f.at(7.1, 0.44), f.at(tau + 0.2, 0.375), color=GREY, width=0.8)
    f.text(7.2, 0.9, "the rectangle and the region under", pos="right", color="#92400E")
    f.text(7.2, 0.81, "the curve have the same area", pos="right", color="#92400E")


@figure("p10-03-straight-on-a-log", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two graphs of the same decay over ten hours. Left, on an axis from 0 to 1000 with equal steps, the line is curved. Right, on an axis with the steps 1, 10, 100 and 1000, it is straight.")
def straight(c):
    """P10, Chapter 3, fig:clk-log."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.2, 1.3, 6.2, 5.9), (0, 10), (0, 1000))
    f.axes(xticks=range(0, 11, 2), yticks=(0, 250, 500, 750, 1000), xlabel="time, hours", ylabel="atoms, equal steps", fy=comma)
    f.curve(lambda t: 1000 * left(t, 2), color=MOTHER, width=2.2)
    g = Plot(c, (8.2, 1.3, 13.2, 5.9), (0, 10), (0, 3))
    g.axes(xticks=range(0, 11, 2), yticks=(0, 1, 2, 3), xlabel="time, hours", ylabel="atoms, equal factors", fy=powers)
    g.curve(lambda t: log(1000 * left(t, 2)), color=MOTHER, width=2.2)
    a, b = math.log10(400), math.log10(200)
    t = 2 * math.log2(1000 / 400)
    g.c.segment(g.at(t, a), g.at(t + 2, a), color=INK, width=1.0, dash="dashed")
    g.c.segment(g.at(t + 2, a), g.at(t + 2, b), color=INK, width=1.0, dash="dashed")
    g.text(t + 1.1, a + 0.17, "2 hours", pos="right")
    g.text(t + 2.2, a - 0.17, "one half", pos="right")


def many(c, frame, x1, y0, y1, curves, xticks, xlabel, ylabel):
    """Straight lines on an axis with equal factors, with a fine grid. curves: name, start, half-life, place of the name."""
    f = Plot(c, frame, (0, x1), (y0, y1))
    for k in range(math.floor(y0), math.ceil(y1)):
        for m in range(1, 10):
            v = k + math.log10(m)
            if y0 < v <= y1:
                f.level(v, color="#D1D5DB" if m == 1 else "#ECEEF1", width=0.8 if m == 1 else 0.6, dash="solid")
    for x in xticks:
        f.upright(x, color="#ECEEF1", width=0.6, dash="solid")
    f.axes(xticks=xticks, yticks=[k for k in range(math.ceil(y0), math.floor(y1) + 1)], xlabel=xlabel, ylabel=ylabel, fy=powers)
    for name, start, half, x, dy, dash in curves:
        end = min(x1, half * math.log2(start / 10**y0))
        t = np.linspace(0, end, 50)
        f.points(t, log(start * left(t, half)), color=INK, width=1.9, dash=dash)
        f.text(x, float(log(start * left(x, half))) + dy, "\\textbf{" + name + "}")
    return f


@figure("p10-03-check-which-half-life", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Three straight falling lines on an axis with equal factors, from 0 to 48 hours. A starts at 1000 and is at 250 after 24 hours. B starts at 400 and is at 200 after 48 hours. C starts at 1600 and is at 100 after 16 hours.")
def which_half(c):
    """P10, Chapter 3, fig:clk-which-half."""
    page(c, FULL, 3.0)
    many(c, (1.5, 1.3, 13.0, 6.7), 48, 1, 3.3, (("A", 1000, 12, 20, 0.14, "solid"), ("B", 400, 48, 40, 0.13, "solid"), ("C", 1600, 4, 10, 0.17, "solid")),
         range(0, 49, 4), "time, hours", "atoms, on an axis with equal factors")


@figure("p10-03-problem-five-readings", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Five open rings on an axis with equal factors: 3984 counts at 0 hours, 2463 at 5, 1477 at 10, 896 at 15 and 530 at 20 hours. They lie near a straight line, which is not drawn.")
def five_readings(c):
    """P10, Chapter 3, fig:clk-problem-five."""
    page(c, FULL, 2.7)
    f = many(c, (1.5, 1.3, 13.0, 5.95), 24, 2, 4, (), range(0, 25, 5), "time, hours", "counts per minute, on an axis with equal factors")
    x, y = (0, 5, 10, 15, 20), (3984, 2463, 1477, 896, 530)
    f.rings(x, log(y), color=INK, r=2.6)
    for u, v in zip(x, y, strict=True):
        f.text(u + 0.4, float(math.log10(v)) + 0.12, str(v), pos="right")


@figure("p10-03-problem-mixed-curve", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="One line on an axis with equal factors, from 0 to 24 hours. It starts at 2000, falls steeply to about 250 at 6 hours, bends, and goes on as a flat straight line to 50 at 24 hours.")
def mixed(c):
    """P10, Chapter 3, fig:clk-problem-mixed."""
    page(c, FULL, 3.0)
    f = many(c, (1.5, 1.3, 13.0, 6.7), 24, 1, 3.4, (), range(0, 25, 3), "time, hours", "counts per minute, on an axis with equal factors")
    f.curve(lambda t: log(1800 * left(t, 1.5) + 200 * left(t, 12)), color=INK, width=2.0)


@figure("p10-03-problem-missing-stair", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Activity against time from 0 to 8000 years. Thorium-230 is a level line at 1.0. Radium-226 starts at 0.6 and comes up to it: 0.8 after 1600 years, 0.9 after 3200, almost 1 after 8000.")
def missing_stair(c):
    """P10, Chapter 3, fig:clk-problem-stair."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.4, 1.3, 13.0, 5.7), (0, 8000), (0.5, 1.1))
    for y in (0.6, 0.7, 0.8, 0.9, 1.0):
        f.level(y, color="#ECEEF1", width=0.6, dash="solid")
    f.axes(xticks=range(0, 8001, 1600), yticks=(0.5, 0.6, 0.7, 0.8, 0.9, 1.0), xlabel="time, years", ylabel="activity, thorium-230 = 1", fy="{:.1f}", fx=comma)
    f.curve(lambda t: left(t, 75584 * 1e9), color=INK, width=1.6, dash="dashed")
    f.curve(lambda t: 1 - 0.4 * left(t, 1600), color=MOTHER, width=2.2)
    f.text(300, 1.045, "thorium-230", pos="right")
    f.text(1100, 0.705, "radium-226", color=MOTHER, pos="right")


COUNTS = (14273, 14104, 14502, 14716, 14388, 14494, 14496, 14436, 14435, 14479, 14294, 14125, 14103, 14413, 14386, 14322, 14027, 14295, 14318, 14197, 14227, 14605, 14501, 14430)


@figure("p10-03-problem-day-count", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Twenty-four open rings, one for each hour of a day. They scatter between 14,027 and 14,716 around the middle of 14,357, and show no rise and no fall.")
def day_count(c):
    """P10, Chapter 3, fig:clk-problem-day."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.7, 1.3, 13.1, 6.0), (0, 24), (13800, 14900))
    for y in range(14000, 14801, 200):
        f.level(y, color="#ECEEF1", width=0.6, dash="solid")
    f.axes(xticks=range(0, 25, 4), yticks=range(13800, 14801, 200), xlabel="hour of the day", ylabel="counts in one hour, the axis begins at 13,800", fy=comma)
    mean = sum(COUNTS) / 24
    f.level(mean, color=GREY)
    f.rings([k + 0.5 for k in range(24)], COUNTS, color=INK, r=2.3)


@figure("p10-03-pile-of-counts", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Counts against days from 0 to 60 on an axis with equal factors. Twelve open rings fall steeply from 9096 and then flatly to 121. A flat dashed line goes through the last four, from 926 at day 0. Eight small squares lie on a steep dashed line from about 8200 to 80.")
def pile(c):
    """P10, Chapter 3, fig:clk-pile."""
    page(c, FULL, 3.3)
    rows = [(float(r["day"]), float(r["counts"])) for r in table("chain-model", "pile.csv")]
    end = max(r[0] for r in rows) + 2
    f = many(c, (1.5, 1.3, 13.0, 7.4), end, 1.7, 4.15, (), range(0, int(end) + 1, 10), "day", "counts, on an axis with equal factors")
    f.curve(lambda t: log(925.8 * left(t, 20.34)), color="#B45309", width=1.5, dash="dashed")
    stop = 2.98 * math.log2(8194 / 10**1.7)
    f.curve(lambda t: log(8194 * left(t, 2.98)), 0, stop, color=MOTHER, width=1.5, dash="dashed")
    f.rings([r[0] for r in rows], log([r[1] for r in rows]), color=INK, r=2.4)
    rest = [(d, n - 925.8 * float(left(d, 20.34))) for d, n in rows[:-4]]
    f.squares([r[0] for r in rest], log([r[1] for r in rest]), color=MOTHER)
    f.text(end * 0.52, 2.86, "flat line: halves in 20.3 days", pos="right", color="#92400E")
    f.text(end * 0.2, 3.75, "ring: the count", pos="right")
    f.text(end * 0.2, 3.58, "square: what is left without the flat part, halves in 3.0 days", pos="right", color=MOTHER)


