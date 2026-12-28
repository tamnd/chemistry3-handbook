"""P10, Chapter 10: the sums of a reaction, the proof of 1934, hits as areas, and who pays. The energies come from the masses in data/P10/making-nuclei."""

from _p10_mkn import ALPHA, BACK, DAUGHTER, FILL, FULL, GREY, INK, MARK, MOTHER, NEUTRON, PALE, PROTON, Plot, box, card, figure, heap, lines, math, neutron, np, page, proton, rect, table, tint, way, words

Q = {(r["before"], r["after"]): float(r["Q_MeV"]) for r in table("making-nuclei", "energies.csv")}


def bottle(c, x, y, active, places=16, w=1.5, h=1.75):
    """A small closed glass with its lower left corner at (x, y): `active` of the places are technetium-99m, the others pale rings."""
    rect(c, x, y, x + w, y + h, color="#7B8794", fill="#EEF5FA", width=1.3)
    rect(c, x + 0.4, y + h, x + w - 0.4, y + h + 0.28, color="#7B8794", fill="#D9DEE5", width=1.1)
    order = np.random.default_rng(4).permutation(places)[:active]
    for k in range(places):
        u, v = x + 0.27 + 0.32 * (k % 4), y + 0.3 + 0.36 * (k // 4)
        on = k in order
        c.circle((u, v), 0.115, color=DAUGHTER if on else "#B4BAC4", fill=DAUGHTER if on else "white", width=0.8, layer=MARK)


@figure("p10-10-opening-grey-box", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Two halves. Monday at eight: a closed grey box with the sign for radiation, an arrow, and a small bottle with 16 orange dots. Tuesday at eight: the bottle of Monday has one orange dot of 16 left, and the same box gives a new bottle with 12 orange dots.")
def opening(c):
    """P10, Chapter 10, fig:mkn-opening. Each dot is one part in 16 of the activity of Monday."""
    page(c, FULL, 2.9)
    assert round(16 * 0.5 ** (24 / 6.0072)) == 1 and round(16 * 0.777) == 12
    words(c, 2.9, 6.9, "\\textbf{Monday, eight o'clock}")
    words(c, 9.9, 6.9, "\\textbf{Tuesday, eight o'clock}")
    c.segment((6.25, 1.6), (6.25, 7.1), color=PALE, width=1.0)
    box(c, 0.2, 3.2, 2.5, 2.3)
    way(c, (2.85, 4.3), (3.75, 4.3), color=DAUGHTER, width=1.8)
    bottle(c, 3.95, 3.4, 16)
    words(c, 4.7, 2.75, "the first")
    words(c, 4.7, 2.3, "solution")
    box(c, 8.4, 3.2, 2.5, 2.3)
    way(c, (11.05, 4.3), (11.65, 4.3), color=DAUGHTER, width=1.8)
    bottle(c, 11.8, 3.4, 12)
    words(c, 12.55, 2.75, "a second")
    words(c, 12.55, 2.3, "solution")
    bottle(c, 6.6, 3.4, 1)
    words(c, 7.35, 2.75, "the first,")
    words(c, 7.35, 2.3, "a day old")
    words(c, 1.45, 2.75, "the box")
    words(c, 9.65, 2.75, "the same box,")
    words(c, 9.65, 2.3, "not filled again")
    c.circle((3.0, 0.95), 0.115, color=DAUGHTER, fill=DAUGHTER, width=0.8, layer=MARK)
    words(c, 3.25, 0.95, "one part in 16 of the activity of Monday's solution", pos="right")


@figure("p10-10-sums-in-a-reaction", size=(FULL, 3.1), aspect="auto", kind="particles",
        alt="Above, nitrogen-14 and helium-4 as heaps of discs, an arrow, then oxygen-17 and one proton. Below, two rows of the account: 7 and 2 protons become 8 and 1, and 7 and 2 neutrons become 9 and 0. Each row has nine discs on both sides.")
def sums(c):
    """P10, Chapter 10, fig:mkn-sums."""
    page(c, FULL, 3.1)
    for x, name, z, n in ((1.7, "nitrogen-14", 7, 7), (4.5, "helium-4", 2, 2), (8.8, "oxygen-17", 8, 9), (12.0, "proton", 1, 0)):
        heap(c, x, 6.1, z, n, 0.17)
        words(c, x, 4.85, name)
    words(c, 3.2, 6.1, "+", size="large")
    words(c, 10.6, 6.1, "+", size="large")
    way(c, (5.7, 6.1), (7.1, 6.1), width=1.8)
    for y, name, draw, left, right in ((3.2, "protons", proton, (7, 2), (8, 1)), (1.3, "neutrons", neutron, (7, 2), (9, 0))):
        words(c, 0.1, y + 0.72, name, pos="right", color=PROTON if name == "protons" else NEUTRON)
        for x0, (a, b) in ((0.3, left), (7.6, right)):
            for k in range(a + b):
                draw(c, x0 + 0.42 * k + (0.45 if k >= a else 0), y, 0.15)
            words(c, x0 + 2.1, y - 0.6, f"{a} + {b} = {a + b}")
        way(c, (5.7, y), (6.9, y), color=GREY, width=1.2)
    c.segment((0.1, 4.4), (13.3, 4.4), color=PALE, width=0.9)


@figure("p10-10-still-clicking", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Counts in each half minute against time. For three minutes with the source they scatter around 100. After the source is taken away at time zero they fall along a curve to 50 at 2.5 minutes, 25 at 5 and 12 at 7.5 minutes. A dashed line falls to zero at once.")
def clicking(c):
    """P10, Chapter 10, fig:mkn-still-clicking. Invented counts with the scatter of counting."""
    page(c, FULL, 3.0)
    f = Plot(c, (1.3, 1.3, 13.1, 6.7), (-3, 10), (0, 130))
    f.axes(xticks=range(-2, 11, 2), yticks=(0, 25, 50, 75, 100, 125), xlabel="time, minutes", ylabel="counts in half a minute")
    f.room(-3, 0, color=ALPHA, k=0.86)
    f.curve(lambda t: 100 * 0.5 ** (t / 2.5), 0, 10, color=DAUGHTER, width=2.0)
    f.curve(lambda t: 100 + 0 * t, -3, 0, color=DAUGHTER, width=2.0)
    f.points((0, 0, 10), (100, 0.8, 0.8), color=GREY, width=1.6, dash="dashed")
    t = np.arange(-2.75, 10, 0.5)
    seen = np.random.default_rng(1934).poisson(np.where(t < 0, 100, 100 * 0.5 ** (t / 2.5)))
    f.rings(t, seen, color=DAUGHTER, r=2.2)
    f.text(-1.5, 20, "source there")
    f.text(0.25, 121, "source taken away", pos="right")
    f.text(4.3, 47, "what was seen: half every 2.5 minutes", color=DAUGHTER, pos="right")
    f.text(0.35, 9, "if only hits made them", color=GREY, pos="right")


@figure("p10-10-a-chemists-proof", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Left a sheet with many grey aluminium atoms and three orange active atoms. Two arrows lead to two fields. The gas, above, holds hydrogen molecules and the three orange atoms, and it is marked active. The liquid, below, holds the grey atoms and is marked silent.")
def proof(c):
    """P10, Chapter 10, fig:mkn-proof. The idea, with no apparatus."""
    page(c, FULL, 2.8)
    hot = {(1, 2), (3, 0), (4, 3)}
    for i in range(6):
        for j in range(4):
            on = (i, j) in hot
            c.circle((0.6 + 0.5 * i, 2.9 + 0.5 * j), 0.2, color=DAUGHTER if on else "#7B8794", fill=DAUGHTER if on else "#D5DAE1", width=0.9, layer=MARK)
    words(c, 1.85, 5.3, "the sheet, hit before")
    way(c, (3.7, 4.2), (5.4, 5.3), color=DAUGHTER, width=1.8)
    way(c, (3.7, 3.3), (5.4, 1.9), color="#7B8794", width=1.8)
    card(c, 5.6, 3.95, 10.3, 6.6, color="#8FB3CC", fill="#F3F9FD")
    card(c, 5.6, 0.5, 10.3, 3.15, color="#6E9CBC", fill="#D3E6F3")
    for x, y in ((6.2, 5.9), (7.5, 5.35), (8.4, 6.1), (9.6, 5.5), (6.6, 4.6), (8.6, 4.5), (9.7, 4.35)):
        for u in (-0.09, 0.09):
            c.circle((x + u, y), 0.11, color=GREY, fill="white", width=0.8, layer=MARK)
    for x, y in ((6.9, 6.05), (7.6, 4.5), (9.1, 5.1)):
        c.circle((x, y), 0.2, color=DAUGHTER, fill=DAUGHTER, width=0.9, layer=MARK)
    rng = np.random.default_rng(13)
    for k in range(21):
        c.circle((6.1 + 0.62 * (k % 7) + rng.uniform(-0.1, 0.1), 1.0 + 0.8 * (k // 7) + rng.uniform(-0.12, 0.12)), 0.2, color="#7B8794", fill="#D5DAE1", width=0.9, layer=MARK)
    lines(c, 10.55, 5.75, ("\\textbf{the gas}", "hydrogen, and", "with it the activity"), color=DAUGHTER)
    lines(c, 10.55, 2.3, ("\\textbf{the liquid}", "all the aluminium,", "and it is silent"), color="#4B5563")


@figure("p10-10-check-new-or-dirty", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="A table with four findings and three ideas: old dirt, active aluminium, phosphorus. The findings are: before the experiment the sheet does not click; the activity falls by half in about three minutes each time; after the sheet is dissolved the activity is in the gas; boron treated the same way has another half-life, about eleven minutes. The twelve boxes are empty.")
def dirty(c):
    """P10, Chapter 10, fig:mkn-check-dirty. The boxes stay empty."""
    page(c, FULL, 3.2)
    xs = (8.75, 10.6, 12.45)
    for x, two in zip(xs, (("old", "dirt"), ("active", "aluminium"), ("phos-", "phorus")), strict=True):
        lines(c, x, 7.65, two, pos="center")
    rows = (("Before the experiment the sheet", "does not click."), ("The activity falls by half in about", "three minutes, each time."),
            ("After the sheet is dissolved,", "the activity is in the gas."), ("Boron, treated the same way, has", "another half-life: eleven minutes."))
    for k, two in enumerate(rows):
        y = 6.0 - 1.55 * k
        c.segment((0.1, y + 0.78), (13.36, y + 0.78), color=PALE, width=0.9)
        words(c, 0.35, y + 0.23, f"\\textbf{{{k + 1}}}")
        lines(c, 0.85, y + 0.23, two)
        for x in xs:
            card(c, x - 0.35, y - 0.35, x + 0.35, y + 0.35, color="#6B7280", width=1.1, r=0.08)


@figure("p10-10-target-board", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Left a wide board with fifteen tiny dots and twelve crosses where particles came down. No cross lies on a dot. Right one nucleus drawn large as a disc with the radius 3.6 femtometres and the area 0.41 barn. One particle comes down inside, a hit, and one outside, a miss.")
def board(c):
    """P10, Chapter 10, fig:mkn-target."""
    page(c, FULL, 3.0)
    rect(c, 0.2, 1.0, 7.4, 6.4, color="#7B8794", fill="#F1F3F6", width=1.0)
    dots = [(0.95 + 1.42 * i + (0.35 if j % 2 else 0), 1.75 + 1.95 * j) for j in range(3) for i in range(5)]
    rng, crosses = np.random.default_rng(27), []
    while len(crosses) < 12:
        x, y = rng.uniform(0.5, 7.1), rng.uniform(1.3, 6.1)
        if all(math.hypot(x - u, y - v) > 0.3 for u, v in dots) and all(math.hypot(x - u, y - v) > 0.8 for u, v in crosses):
            crosses.append((x, y))
    for x, y in dots:
        c.circle((x, y), 0.05, color=INK, fill=INK, width=0.4, layer=MARK)
    for x, y in crosses:
        for s in (-1, 1):
            c.segment((x - 0.11, y - 0.11 * s), (x + 0.11, y + 0.11 * s), color=ALPHA, width=1.6)
    words(c, 3.8, 6.85, "a thin sheet, seen by a particle")
    words(c, 3.8, 0.5, "crosses: twelve particles, twelve misses", color=ALPHA)
    r = 1.45
    assert round(math.pi * 3.6**2) == 41
    c.circle((10.6, 4.0), r, color=INK, fill=tint(MOTHER, 0.8), width=1.4)
    c.segment((10.6, 4.0), (10.6 + r, 4.0), color=INK, width=1.0)
    c.circle((10.6, 4.0), 0.04, color=INK, fill=INK, width=0.4, layer=MARK)
    words(c, 11.35, 4.3, "3.6 fm")
    for x, y, name, u in ((9.9, 3.1, "hit", 10.35), (8.6, 5.9, "miss", 9.2)):
        for s in (-1, 1):
            c.segment((x - 0.13, y - 0.13 * s), (x + 0.13, y + 0.13 * s), color=ALPHA, width=2.0)
        words(c, u, y, name, color=ALPHA)
    words(c, 10.6, 6.85, "one nucleus, drawn large")
    words(c, 10.6, 2.0, "area of the disc:")
    words(c, 10.6, 1.45, "41 fm$^2$ = 0.41 barn")


@figure("p10-10-size-that-is-not-a-size", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Two rows. For a neutron the apparent disc is large at low speed and shrinks to the grey true disc, and its curve falls. For a particle with positive charge the disc is hardly there at low speed and grows when it is fast, and its curve rises. A grey line in both graphs is the area of the true disc.")
def size(c):
    """P10, Chapter 10, fig:mkn-size. Sketches with invented numbers."""
    page(c, FULL, 3.4)
    true = 0.36
    speeds = (0.6, 2.0, 5.0)
    laws = ((5.9, "neutron, no charge", MOTHER, lambda v: 5.0 / v, (1.667, 6)), (1.9, "alpha particle or proton", ALPHA, lambda v: 1.6 * np.exp(-4.0 / v), (0.05, 6)))
    for y, name, color, law, span in laws:
        words(c, 0.1, y + (2.35 if y > 4 else 1.35), "\\textbf{" + name + "}", pos="right", color=color)
        for x, said in zip((1.4, 3.9, 6.0), ("slow", "middle", "fast"), strict=True):
            words(c, x, y - 1.35, said, color=GREY)
        for x, v in zip((1.4, 3.9, 6.0), speeds, strict=True):
            area = float(law(v))
            c.circle((x, y + 0.1), true * math.sqrt(area), color=color, fill=tint(color, 0.7), width=1.2, layer=FILL)
            c.circle((x, y + 0.1), true, color=GREY, width=1.4, dash="dashed", layer=MARK)
        f = Plot(c, (8.2, y - 1.15, 13.1, y + 1.55), (0, 6), (0, 3))
        f.axes(xlabel="speed", ylabel="apparent area")
        f.level(1, color=GREY, width=1.4)
        f.curve(law, *span, color=color, width=2.2)
        f.text(0.15, 1.25, "true disc", color=GREY, pos="right")


@figure("p10-10-pay-or-gain", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Five steps from a common level. Aluminium-27 and alpha to silicon-30 and a proton goes down by 2.37 MeV, nitrogen-14 and a neutron to carbon-14 and a proton goes down by 0.63. Nitrogen-14 and alpha to oxygen-17 goes up by 1.19, oxygen-16 and a neutron to carbon-13 goes up by 2.22, and aluminium-27 and alpha to phosphorus-30 goes up by 2.64.")
def pay(c):
    """P10, Chapter 10, fig:mkn-pay. Energies from data/P10/making-nuclei/extract/energies.csv."""
    page(c, FULL, 3.3)
    five = ((("Al-27 + $\\alpha$", "Si-30 + p"), "aluminium-27 + helium-4", "silicon-30 + hydrogen-1"), (("N-14 + n", "C-14 + p"), "nitrogen-14 + neutron", "carbon-14 + hydrogen-1"),
            (("N-14 + $\\alpha$", "O-17 + p"), "nitrogen-14 + helium-4", "oxygen-17 + hydrogen-1"), (("O-16 + n", "C-13 + $\\alpha$"), "oxygen-16 + neutron", "carbon-13 + helium-4"),
            (("Al-27 + $\\alpha$", "P-30 + n"), "aluminium-27 + helium-4", "phosphorus-30 + neutron"))
    f = Plot(c, (1.0, 0.7, 13.3, 7.6), (0, 5), (-3.4, 3.4))
    f.axes(yticks=(-3, -2, -1, 0, 1, 2, 3), bottom=False, ylabel="energy of the products, MeV")
    f.level(0, color=GREY, width=1.0)
    for k, (names, before, after) in enumerate(five):
        q = Q[(before, after)]
        x = k + 0.5
        color = MOTHER if q > 0 else DAUGHTER
        c.segment(f.at(k + 0.1, 0), f.at(k + 0.62, 0), color=INK, width=2.4)
        c.segment(f.at(k + 0.38, -q), f.at(k + 0.9, -q), color=color, width=2.4)
        way(c, f.at(x, 0), f.at(x, -q + (0.06 if q > 0 else -0.06)), color=color, width=1.8)
        sign = "$-$" if q > 0 else "+"
        f.text(x + 0.1, -q / 2, f"{sign}{abs(q):.2f}", color=color, pos="right")
        lower = 0.5 if q > 0 else -0.95
        f.text(x, lower + 0.45, names[0])
        f.text(x, lower, "$\\to$ " + names[1])
    f.text(1.0, 2.6, "sets energy free", color=MOTHER)
    f.text(3.5, -2.4, "has to be paid", color=DAUGHTER)


@figure("p10-10-check-does-it-need-energy", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Two rows with the masses before and after. A: oxygen-16 and a neutron, 17.003580, become carbon-13 and an alpha particle, 17.005958. B: nitrogen-14 and a neutron, 15.011739, become carbon-14 and a proton, 15.011067.")
def need(c):
    """P10, Chapter 10, fig:mkn-check-energy."""
    page(c, FULL, 2.1)
    words(c, 3.8, 4.8, "before", color=GREY)
    words(c, 10.0, 4.8, "after", color=GREY)
    for y, name, one, m1, two, m2 in ((3.3, "A", "oxygen-16 + neutron", "17.003580 u", "carbon-13 + alpha particle", "17.005958 u"),
                                      (1.2, "B", "nitrogen-14 + neutron", "15.011739 u", "carbon-14 + proton", "15.011067 u")):
        words(c, 0.4, y, "\\textbf{" + name + "}")
        card(c, 1.2, y - 0.75, 6.2, y + 0.75, fill="#F6F7F9")
        card(c, 7.5, y - 0.75, 12.9, y + 0.75, fill="#F6F7F9")
        words(c, 3.7, y + 0.3, one)
        words(c, 3.7, y - 0.3, m1)
        words(c, 10.2, y + 0.3, two)
        words(c, 10.2, y - 0.3, m2)
        way(c, (6.4, y), (7.3, y), width=1.6)


assert abs(1.008665 + 15.994915 - 17.003580) < 1e-9 and abs(13.003355 + 4.002603 - 17.005958) < 1e-9
assert abs(14.003074 + 1.008665 - 15.011739) < 1e-9 and abs(14.003242 + 1.007825 - 15.011067) < 1e-9
