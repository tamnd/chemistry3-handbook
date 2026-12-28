"""P10, Chapter 10: the generator as a principle, and the activities of mother and daughter after a wash. No apparatus is shown, and the liquid has no name."""

from _p10_mkn import DAUGHTER, FILL, FULL, GRAIN, GREY, INK, L1, L2, MARK, MOTHER, PALE, SHARE, TOP, WATER, Plot, box, card, cross, daughter, figure, ion, lines, math, mother, np, page, rect, tint, washed, way, words

LEAD, GLASS = "#6B7280", "#7B8794"


def grain(c, x0, x1, y, h=0.7):
    """The surface of a grain with its positive charges, from x0 to x1, with the top at y."""
    rect(c, x0, y - h, x1, y, color="#8C7A58", fill=tint(GRAIN, 0.45), width=1.1)
    for x in np.arange(x0 + 0.35, x1 - 0.1, 0.7):
        words(c, float(x), y - 0.28, "+")


def column(c, x, y0, y1, w, held, seed=3):
    """The column with grains and the held mothers: a plain tube, for the idea."""
    rect(c, x, y0, x + w, y1, color=GLASS, fill="#F3F8FC", width=1.4)
    rng = np.random.default_rng(seed)
    rows, columns = int((y1 - y0 - 0.5) / 0.42), int((w - 0.1) / 0.42)
    spots = [(x + 0.28 + 0.42 * i + (0.1 if j % 2 else -0.02), y0 + 0.3 + 0.42 * j) for j in range(rows) for i in range(columns)]
    for u, v in spots:
        c.circle((u, v), 0.18, color="#8C7A58", fill=tint(GRAIN, 0.45), width=0.8, layer=FILL)
    for k in rng.permutation(len(spots))[:held]:
        c.circle((spots[k][0] + 0.09, spots[k][1] + 0.1), 0.1, color=MOTHER, fill=MOTHER, width=0.6, layer=MARK)


@figure("p10-10-charge-holds-and-lets-go", size=(FULL, 2.8), aspect="auto", kind="mechanism",
        alt="Three pictures of a surface with positive charges and a stream of liquid above it. First a molybdate ion with two negative charges sits on the surface. Then it decays, sends out an electron and becomes pertechnetate with one charge. Last the pertechnetate ion leaves with the stream, and a second molybdate ion, which has not decayed, stays.")
def charge(c):
    """P10, Chapter 10, fig:mkn-charge. Schematic."""
    page(c, FULL, 2.8)
    for k, title in enumerate(("1 held", "2 the decay", "3 let go")):
        x = 0.1 + 4.5 * k
        words(c, x + 2.1, 6.75, "\\textbf{" + title + "}")
        rect(c, x, 2.4, x + 4.25, 6.3, color=tint(WATER, 0.82), fill=tint(WATER, 0.82), width=0.2)
        grain(c, x, x + 4.25, 2.4)
        for u in (0.3, 2.3):
            way(c, (x + u, 5.95), (x + u + 1.1, 5.95), color=WATER, width=1.4)
        ion(c, x + 1.05, 2.85, "Mo", 1.0)
        words(c, x + 1.05, 3.55, "2$-$", color=MOTHER)
        if k == 0:
            ion(c, x + 3.15, 2.85, "Mo", 1.0)
            words(c, x + 3.15, 3.55, "2$-$", color=MOTHER)
        elif k == 1:
            ion(c, x + 3.15, 2.85, "Tc", 1.0)
            words(c, x + 2.6, 3.55, "1$-$", color=DAUGHTER)
            way(c, (x + 3.3, 3.25), (x + 3.75, 4.7), color="#1D4ED8", width=1.4)
            words(c, x + 3.55, 5.05, "electron", color="#1D4ED8")
        else:
            c.path([(x + 1.9, 3.3), (x + 2.1, 4.1), (x + 2.55, 4.6)], smooth=True, color=DAUGHTER, width=1.2, dash="dashed")
            ion(c, x + 3.0, 4.85, "Tc", 1.0)
            words(c, x + 3.6, 4.85, "1$-$", color=DAUGHTER, pos="right")
    ion(c, 1.2, 0.8, "Mo", 0.9)
    words(c, 1.7, 0.8, "molybdate, holds the mother", pos="right")
    ion(c, 7.5, 0.8, "Tc", 0.9)
    words(c, 8.0, 0.8, "pertechnetate, holds the daughter", pos="right")


@figure("p10-10-generator-cut-open", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A sketch of the principle. A column of grains holds teal mothers. An arrow for the liquid enters above, and below the liquid leaves with orange daughters. A thick grey frame around the column stands for the lead.")
def cut(c):
    """P10, Chapter 10, fig:mkn-generator. The principle only: nothing here is a drawing of an apparatus."""
    page(c, FULL, 3.0)
    rect(c, 3.6, 1.3, 9.0, 6.3, color=LEAD, fill="#B3B9C3", width=1.4)
    rect(c, 5.0, 2.3, 7.6, 5.3, color=LEAD, fill="white", width=1.0)
    column(c, 5.5, 2.5, 5.1, 1.6, 12)
    way(c, (6.3, 7.2), (6.3, 5.25), color=WATER, width=2.6)
    way(c, (6.3, 2.4), (6.3, 0.35), color=WATER, width=2.6)
    for y, d in ((1.75, 0.3), (1.35, -0.3), (0.95, 0.3)):
        c.circle((6.3 + d, y), 0.12, color=DAUGHTER, fill=DAUGHTER, width=0.6, layer=MARK)
    words(c, 6.6, 7.0, "a clear liquid", pos="right", color=WATER)
    lines(c, 9.5, 5.6, ("thick lead, because both", "send out gamma rays"))
    c.segment((9.4, 5.45), (8.5, 5.2), color=GREY, width=0.9)
    lines(c, 9.5, 3.8, ("\\textbf{the mother}, held", "on the grains"), color=MOTHER)
    c.segment((9.4, 3.65), (7.0, 3.7), color=GREY, width=0.9)
    lines(c, 6.9, 0.8, ("\\textbf{the daughter}, brought out", "by the liquid"), color=DAUGHTER)
    lines(c, 0.2, 5.6, ("A sketch of the", "idea, not to scale"), color=GREY)


def grow(f, end, start=0.0):
    f.curve(mother, start, end, color=MOTHER, width=2.2)
    f.curve(daughter, start, end, color=DAUGHTER, width=2.2)


@figure("p10-10-three-views-a-generator", size=(FULL, 2.8), aspect="auto", kind="three-views",
        alt="Three pictures. Left the column with grains and teal mothers, with orange daughters leaving below. In the middle the surface of a grain: a molybdate ion is held and a pertechnetate ion leaves. Right two curves for 48 hours: the mother falls slowly and the daughter climbs from zero and then falls with it.")
def views(c):
    """P10, Chapter 10, fig:mkn-three-views."""
    page(c, FULL, 2.8)
    for x, name in ((1.8, "the column"), (6.0, "the ions"), (11.0, "the activities")):
        words(c, x, 6.8, "\\textbf{" + name + "}")
    column(c, 1.0, 1.9, 5.3, 1.6, 14)
    way(c, (1.8, 6.4), (1.8, 5.45), color=WATER, width=2.2)
    way(c, (1.8, 1.8), (1.8, 0.4), color=WATER, width=2.2)
    for y, d in ((1.35, 0.28), (0.95, -0.28)):
        c.circle((1.8 + d, y), 0.12, color=DAUGHTER, fill=DAUGHTER, width=0.6, layer=MARK)
    rect(c, 4.1, 2.4, 7.9, 6.0, color=tint(WATER, 0.82), fill=tint(WATER, 0.82), width=0.2)
    grain(c, 4.1, 7.9, 2.4)
    ion(c, 5.0, 2.85, "Mo")
    words(c, 5.0, 3.55, "2$-$", color=MOTHER)
    ion(c, 6.6, 4.75, "Tc")
    words(c, 6.6, 5.4, "1$-$", color=DAUGHTER)
    way(c, (7.0, 4.75), (7.75, 4.75), color=WATER, width=1.6)
    words(c, 6.0, 1.2, "one is held, one leaves")
    f = Plot(c, (9.2, 1.5, 13.1, 5.6), (0, 48), (0, 1.05))
    f.axes(xticks=(0, 24, 48), yticks=(0, 0.5, 1), xlabel="hours after a wash", ylabel="activity")
    grow(f, 48)
    f.text(20, 0.95, "mother", color=MOTHER, pos="right")
    f.text(19, 0.45, "daughter", color=DAUGHTER, pos="right")


@figure("p10-10-top-after-a-day", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Activity against hours after a wash, up to 72 hours, with 1 for the molybdenum at the wash. The molybdenum falls slowly from 1. The technetium-99m climbs from 0 to its top of 0.69 at 22.8 hours, where the molybdenum has 0.79, and then falls with it.")
def top(c):
    """P10, Chapter 10, fig:mkn-top."""
    page(c, FULL, 3.3)
    f = Plot(c, (1.4, 1.3, 13.1, 7.4), (0, 72), (0, 1.05))
    f.axes(xticks=range(0, 73, 12), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), xlabel="time after a wash, hours", ylabel="activity, with 1 for the mother at the wash", fy="{:.1f}")
    grow(f, 72)
    m, d = float(mother(TOP)), float(daughter(TOP))
    assert abs(d / m - SHARE) < 1e-9 and round(float(daughter(22.8)), 3) == 0.689 and round(float(mother(22.8)), 3) == 0.787
    f.upright(TOP, 0, m)
    f.dots([TOP, TOP], [m, d], r=2.6)
    f.text(TOP + 1.2, 0.06, "the top: 22.8 h", pos="right")
    f.text(TOP + 1.2, 0.28, "0.689 is 87.6 percent of 0.787", pos="right")
    f.text(11, 0.97, "mother, molybdenum-99", color=MOTHER, pos="right")
    f.text(36, 0.44, "daughter, technetium-99m", color=DAUGHTER, pos="right")


@figure("p10-10-cow-of-each-morning", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Six days from Monday to Saturday, with a wash each morning at eight. The molybdenum falls from 1 to 0.28. The technetium-99m climbs from zero during each day and falls to zero at each wash. The washes give 0.69, 0.53, 0.42, 0.32 and 0.25 from Tuesday to Saturday.")
def cow(c):
    """P10, Chapter 10, fig:mkn-cow."""
    page(c, FULL, 3.4)
    f = Plot(c, (1.4, 1.4, 13.1, 7.6), (0, 126), (0, 1.05))
    f.axes(yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), ylabel="activity, with 1 for the mother on Monday at eight", fy="{:.1f}")
    for k, name in enumerate(("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")):
        u, v = f.at(24 * k, 0)
        c.segment((u, v), (u, v - 0.13), color=INK, width=1.0)
        words(c, u + (0.1 if k == 0 else 0), v - 0.45, name)
    words(c, 7.2, 0.35, "each mark is eight o'clock in the morning")
    f.curve(mother, 0, 126, color=MOTHER, width=2.2)
    for xs, ys in washed([24 * k for k in range(1, 6)], 126):
        f.points(xs, ys, color=DAUGHTER, width=2.0)
    for k, want in enumerate((0.69, 0.53, 0.42, 0.32, 0.25)):
        y = float(daughter(24, float(mother(24 * k))))
        assert round(y, 2) == want
        f.dots([24 * (k + 1)], [y], r=2.2, color=DAUGHTER)
        f.text(24 * (k + 1) - 0.8, y - 0.09, f"{want:.2f}", color=DAUGHTER, pos="left")
    f.text(12, 0.97, "mother, molybdenum-99", color=MOTHER, pos="right")
    f.text(52, 0.72, "daughter, technetium-99m, washed out each morning", color=DAUGHTER, pos="right")


@figure("p10-10-error-box-as-a-store", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Two halves. Left, crossed out: a pile of orange dots that is smaller after each wash. Right: a spring in the rock of which the stream becomes thinner from day to day by itself, and the basin under it fills each time.")
def store(c):
    """P10, Chapter 10, fig:mkn-error-store."""
    page(c, FULL, 2.8)
    c.segment((6.73, 0.4), (6.73, 6.9), color=PALE, width=1.0)
    words(c, 3.3, 6.7, "a pile that each wash makes smaller")
    for x, n, name in ((1.1, 5, "Monday"), (3.3, 4, "Tuesday"), (5.4, 3, "Friday")):
        for j in range(n):
            for i in range(n - j):
                c.circle((x + 0.36 * (i - (n - j - 1) / 2), 1.8 + 0.32 * j), 0.17, color=DAUGHTER, fill=DAUGHTER, width=0.6, layer=MARK)
        words(c, x, 1.0, name)
    cross(c, 3.3, 2.9, 1.45, width=4.0)
    words(c, 10.1, 6.7, "a spring that becomes weaker by itself")
    for k, name in enumerate(("Monday", "Tuesday", "Friday")):
        x = 7.1 + 2.15 * k
        share = float(daughter(24, float(mother((0, 24, 96)[k])))) / float(daughter(24))
        c.polygon([(x, 5.6), (x + 0.75, 5.6), (x + 0.85, 5.0), (x + 0.7, 4.4), (x + 0.8, 3.6), (x, 3.6)], color="#6B7280", fill="#D5D9DF", width=1.1)
        wide = 0.36 * share
        c.path([(x + 0.75, 4.75), (x + 1.1, 4.65), (x + 1.25, 4.2), (x + 1.27, 1.75 + 1.35 * share)], smooth=True, color=tint(DAUGHTER, 0.25), width=28 * wide)
        rect(c, x + 0.52, 1.5, x + 1.98, 1.5 + 1.35 * share, color=tint(DAUGHTER, 0.55), fill=tint(DAUGHTER, 0.55), width=0.2)
        c.path([(x + 0.5, 3.2), (x + 0.5, 1.5), (x + 2.0, 1.5), (x + 2.0, 3.2)], color="#4B5563", width=1.8)
        words(c, x + 1.2, 1.0, name)


def plans(c, second, texts):
    """Two graphs of one day: one wash after 24 hours, and a wash after `second` hours and again after 24."""
    for k, (x0, times, name) in enumerate(((1.0, [24], texts[0]), (7.8, [second, 24], texts[1]))):
        f = Plot(c, (x0, 1.3, x0 + 5.3, 5.9), (0, 26), (0, 1.05))
        f.axes(xticks=(0, 6, 12, 18, 24), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), xlabel="hours after Monday at eight", ylabel="activity", fy="{:.1f}")
        words(c, x0 + 2.65, 7.1, "\\textbf{" + name + "}")
        f.curve(mother, 0, 26, color=MOTHER, width=2.0)
        for xs, ys in washed(times, 26):
            f.points(xs, ys, color=DAUGHTER, width=2.0)
        before = 0
        for t in times:
            f.dots([t], [float(daughter(t - before, float(mother(before))))], r=3.0, color=DAUGHTER)
            before = t
        f.text(8, 1.0, "mother", color=MOTHER, pos="right")
        if k == 0:
            f.text(8.6, 0.38, "daughter", color=DAUGHTER, pos="right")


@figure("p10-10-check-when-to-milk", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two graphs of the activity over a day. In the first the technetium-99m climbs for 24 hours and is washed out once. In the second it is washed out after 12 hours, climbs again from zero and is washed out after 24 hours. Filled dots mark the washes.")
def milk(c):
    """P10, Chapter 10, fig:mkn-check-milk. The values stay out, since the check asks for them."""
    page(c, FULL, 3.0)
    assert abs(float(daughter(12)) - 0.608) < 5e-4 and abs(float(daughter(12, float(mother(12)))) - 0.536) < 5e-4
    plans(c, 12, ("one wash", "two washes"))


@figure("p10-10-problem-two-mornings", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two graphs of the activity over a day. In plan A the technetium-99m is washed out after 24 hours. In plan B it is washed out after 6 hours and again after 24 hours. Filled dots mark the washes.")
def mornings(c):
    """P10, Chapter 10, fig:mkn-problem-mornings."""
    page(c, FULL, 3.0)
    plans(c, 6, ("plan A", "plan B"))


assert L2 > L1 and math.isclose(L2 / L1, 10.974, abs_tol=1e-3)
