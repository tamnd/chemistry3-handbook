"""P10, Chapter 8: how many atoms stand behind an activity, and what they look like beside a grain of salt."""

from _p10_inv import BACK, BLUE, FULL, GREEN, GREY, HOT, INK, VIOLET, Plot, bold, bottle, card, dot, figure, ion, logs, math, np, page, power, sci, spread, tint, words

DAY = 86400.0
NUCLIDES = (("F-18", 109.8 * 60, "beta"), ("Tc-99m", 6.007 * 3600, "gamma"), ("In-111", 2.8047 * DAY, "capture"), ("I-131", 8.025 * DAY, "beta"),
            ("Sr-90", 28.91 * 365.25 * DAY, "beta"), ("C-14", 5700 * 365.25 * DAY, "beta"))
RAY = {"capture": (VIOLET, "EC"), "beta": (BLUE, r"$\beta$"), "gamma": (GREEN, r"$\gamma$")}
BEHIND = {n: t / math.log(2) for n, t, _ in NUCLIDES}
SALT = 6e17


@figure("p10-08-opening-empty-by-morning", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="The same closed bottle twice, on a shelf. In the evening twelve orange dots float in the water, and a counter shows 1000. In the morning six of them float and six sit on the inner side of the glass, and the counter shows 500.")
def opening(c):
    """P10, Chapter 8, fig:inv-opening."""
    page(c, FULL, 3.0)
    rng = np.random.default_rng(3)
    for k, (head, shown, inside) in enumerate((("in the evening", "1000", 12), ("in the morning", "500", 6))):
        x = 0.1 + 6.68 * k
        card(c, x, 0.1, x + 6.55, 7.5, fill=tint("#1E3A5F", 0.82) if k == 0 else tint("#F2B705", 0.88))
        words(c, x + 3.27, 7.1, bold(head))
        c.segment((x + 0.3, 1.0), (x + 6.25, 1.0), color=INK, width=2.2)
        x0, y0, x1, top = bottle(c, x + 0.6, 1.05, 2.7, 5.5, level=0.85)
        for p in spread(rng, (x0 + 0.5, y0 + 0.4, x1 - 0.5, top - 0.35), inside, 0.42):
            ion(c, *p, r=0.12, hot=True)
        if k:
            for u, v in ((x0 + 0.13, 1.9), (x0 + 0.13, 3.0), (x0 + 0.13, 3.9), (x1 - 0.13, 1.6), (x1 - 0.13, 2.7), (x1 - 0.13, 3.6)):
                ion(c, u, v, r=0.12, hot=True)
        card(c, x + 3.95, 1.05, x + 6.2, 3.5, color=INK, fill="white", width=1.2)
        card(c, x + 4.15, 2.3, x + 6.0, 3.2, color=INK, fill=tint(GREEN, 0.85))
        words(c, x + 5.07, 2.75, bold(shown), size="large")
        words(c, x + 5.07, 1.85, "counts per", size="footnotesize")
        words(c, x + 5.07, 1.47, "minute", size="footnotesize")
        words(c, x + 5.07, 4.4, "a drop of it", color=GREY)
        words(c, x + 5.07, 3.93, "at the counter", color=GREY)


@figure("p10-08-atoms-behind-a-click", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Six bars on a scale with one line for each factor of a thousand, from 1 to a million million. Atoms behind one becquerel: fluorine-18 9500, technetium-99m 31,000, indium-111 350,000, iodine-131 1.0 million, strontium-90 1.3 thousand million, carbon-14 260 thousand million. The sign at the foot names the ray, and for indium-111 it is EC, electron capture.")
def click(c):
    """P10, Chapter 8, fig:inv-behind-a-click."""
    want = {"F-18": 9.5e3, "Tc-99m": 3.1e4, "In-111": 3.5e5, "I-131": 1.0e6, "Sr-90": 1.3e9, "C-14": 2.6e11}
    for n, v in want.items():
        assert abs(BEHIND[n] / v - 1) < 0.02, n
    page(c, FULL, 3.1)
    f = Plot(c, (1.4, 1.2, 13.2, 7.1), (0, 6), (0, 12))
    for e in range(3, 13, 3):
        c.segment(f.at(0, e), f.at(6, e), color="#D1D5DB", width=0.7, layer=BACK)
    f.axes(ylabel="atoms behind 1 Bq")
    logs(f, range(0, 13, 3))
    for k, (name, t, ray) in enumerate(NUCLIDES):
        hue, letter = RAY[ray]
        v = math.log10(BEHIND[name])
        (x0, y0), (x1, y1) = f.at(k + 0.15, 0), f.at(k + 0.85, v)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(hue, 0.55), color=hue, width=1.0, layer=1)
        words(c, (x0 + x1) / 2, y1 + (0.28 if k < 5 else -0.35), sci(BEHIND[name]))
        words(c, (x0 + x1) / 2, y0 + 0.35, letter, color=INK)
        words(c, (x0 + x1) / 2, 0.85, bold(name))
        words(c, (x0 + x1) / 2, 0.38, ("109.8 min", "6.007 h", "2.805 d", "8.025 d", "28.91 years", "5700 years")[k], color=GREY)


@figure("p10-08-check-which-is-less", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three bottles with the same label, 1 megabecquerel. Bottle A is the largest and its nuclide has a half-life of 2 hours. Bottle B is small, half-life 60 days. Bottle C has a middle size, half-life 30 years.")
def less(c):
    """P10, Chapter 8, fig:inv-check-less."""
    page(c, FULL, 2.6)
    for x, w, h, name, life in ((0.7, 3.1, 5.0, "A", "2 hours"), (5.95, 1.6, 2.8, "B", "60 days"), (10.2, 2.3, 3.9, "C", "30 years")):
        x0, y0, x1, top = bottle(c, x, 1.35, w, h, level=0.8)
        card(c, x0 + 0.12, y0 + 0.3 * h - 0.36, x1 - 0.12, y0 + 0.3 * h + 0.36, color=INK, fill="white")
        words(c, x + w / 2, y0 + 0.3 * h, "1 MBq")
        words(c, x + w / 2, 0.9, bold(name))
        words(c, x + w / 2, 0.4, "half-life " + life)


@figure("p10-08-scale-of-small", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A line from 1 to ten to the power 20 with one mark for each factor of ten thousand. Above it seven points: fluorine-18 at 9.5 thousand million, technetium-99m at 31 thousand million, indium-111 at 350 thousand million, iodine-131 at ten to the 12, strontium-90 at 1.3 times ten to the 15, carbon-14 at 2.6 times ten to the 17, and a grain of salt at 6 times ten to the 17.")
def scale(c):
    """P10, Chapter 8, fig:inv-scale-of-small."""
    page(c, FULL, 2.9)
    f = Plot(c, (0.7, 1.25, 12.9, 7.0), (0, 20), (0, 1))
    c.arrow((0.7, 1.25), (13.35, 1.25), color=INK, width=1.0)
    for e in range(0, 21, 4):
        u = f.at(e, 0)[0]
        c.segment((u, 1.12), (u, 1.38), color=INK, width=1.0)
        words(c, u, 0.82, power(e), tick=True)
    words(c, 6.8, 0.3, "atoms, or pairs of ions")
    for (name, _, ray), y, side in zip(NUCLIDES, (2.1, 2.85, 3.6, 4.35, 5.1, 5.85), ("left",) * 6, strict=True):
        u = f.at(math.log10(1e6 * BEHIND[name]), 0)[0]
        c.segment((u, 1.25), (u, y), color=GREY, width=0.6)
        dot(c, u, y, color=RAY[ray][0])
        words(c, u - 0.25, y, f"{name}, {sci(1e6 * BEHIND[name])}", pos=side)
    u = f.at(math.log10(SALT), 0)[0]
    c.segment((u, 1.25), (u, 6.35), color=GREY, width=0.6)
    c.polygon([(u - 0.18, 6.35), (u + 0.18, 6.35), (u + 0.18, 6.71), (u - 0.18, 6.71)], fill="white", color=INK, width=1.2)
    words(c, u - 0.4, 6.53, "a grain of salt, $6 \\times 10^{17}$ pairs", pos="left")
    words(c, 0.7, 6.95, "Each nuclide", pos="right", color=GREY)
    words(c, 0.7, 6.5, "with 1 MBq", pos="right", color=GREY)


@figure("p10-08-three-views-a-trace", size=(FULL, 2.5), panels=3, aspect="auto", kind="three-views",
        alt="Three fields. What you see: a clear drop. What is there: water with five orange atoms, two of them on the wall and three in the water, not to scale. What we write: 40 percent on the glass, 60 percent in the water.")
def three(*cs):
    """P10, Chapter 8, fig:inv-three-views."""
    from chb.figlib.particles import three_views

    a, b, d = cs[0] if len(cs) == 1 else cs
    three_views(a, b, d, height=14.1)
    drop = [(5 + 3.0 * math.sin(t) * (0.5 * (1 - math.cos(t))) ** 0.75, 7.0 + 4.6 * math.cos(t)) for t in np.linspace(0, 2 * math.pi, 60)]
    a.polygon(drop, fill="#E3F0FA", color=BLUE, width=1.2)
    a.path([(3.2, 4.6), (3.45, 3.9), (3.95, 3.35)], color="white", width=2.0)
    b.polygon([(0, 0), (1.6, 0), (1.6, 14.1), (0, 14.1)], fill="#C9D3DC", color=None, layer=1)
    b.polygon([(1.6, 0), (10, 0), (10, 14.1), (1.6, 14.1)], fill="#E3F0FA", color=None, layer=0)
    b.segment((1.6, 0), (1.6, 14.1), color=INK, width=1.2)
    for x, y in ((2.1, 3.4), (2.1, 9.6), (5.0, 11.9), (8.2, 7.6), (5.2, 4.2)):
        b.circle((x, y), 0.5, fill=HOT, color=HOT)
    b.text((5.9, 1.0), "not to scale", color="muted")
    d.text((5, 11.2), "on the glass")
    d.text((5, 9.6), "\\textbf{40 \\%}")
    d.text((5, 6.0), "in the water")
    d.text((5, 4.4), "\\textbf{60 \\%}")
