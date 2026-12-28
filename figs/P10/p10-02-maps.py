"""P10, Chapter 2: the map of the nuclides and pieces of it. All squares, half-lives and ways are read from data/P10/ground-states, the energies from data/P10/masses-2020."""

from _nuclides import COUNT, GROUND, KIND, SQUARE, STABLE, box, excess, name, piece, small, whole
from _p10_nls import FULL, GREY, INK, LABEL, PALE, RUST, STRUT, TEAL, Plot, card, figure, nucleus, page, tint, way, words

COLOURS = "real"


def axes_of_map(c, x0, y0, s):
    """The two directions of the whole map, with a few counts."""
    c.arrow((x0 + 80 * s, y0 - 0.4), (x0 + 93 * s, y0 - 0.4), color=INK, width=1.2)
    words(c, x0 + 79 * s, y0 - 0.38, "neutrons", pos="left")
    for n in (0, 50, 100, 150):
        c.segment((x0 + s * (n + 0.5), y0 - 0.02), (x0 + s * (n + 0.5), y0 - 0.12), color=INK, width=0.6)
        c.text((x0 + s * (n + 0.5), y0 - 0.38), STRUT + str(n), size="footnotesize", tick=True)
    for z in (0, 20, 40, 60, 80, 100):
        c.segment((x0 - 0.12, y0 + s * (z + 0.5)), (x0 - 0.02, y0 + s * (z + 0.5)), color=INK, width=0.6)
        c.text((x0 - 0.18, y0 + s * (z + 0.5)), str(z), pos="left", size="footnotesize", gap=0, tick=True)
    c.arrow((x0 - 0.4, y0 + 105 * s), (x0 - 0.4, y0 + 117 * s), color=INK, width=1.2)
    words(c, x0 - 0.2, y0 + 113 * s, "protons", pos="right")


@figure("p10-02-opening-narrow-band", size=(FULL, 3.42), aspect="auto", kind="map",
        alt="A map with one small square for each of 3386 kinds of nuclei, protons upward and neutrons to the right. A broad grey area runs from the lower left to the upper right. Inside it lies a thin black band of 244 squares, which ends at lead.")
def opening(c):
    """P10, Chapter 2, fig:nls-opening."""
    page(c, FULL, 3.42)
    x0, y0, s = 0.95, 0.72, 0.0665
    whole(c, x0, y0, s, {w: (SQUARE["stable"] if w == "stable" else "#C3C9D2") for w in SQUARE})
    axes_of_map(c, x0, y0, s)
    x, y = 1.5, 6.6
    box(c, x, y - 0.13, x + 0.26, y + 0.13, SQUARE["stable"])
    words(c, x + 0.42, y, "244 last", pos="right")
    box(c, x, y - 0.63, x + 0.26, y - 0.37, "#C3C9D2")
    words(c, x + 0.42, y - 0.5, "3142 change by themselves", pos="right")
    assert COUNT["stable"] == 244 and len(GROUND) - 244 == 3142
    for z, n, label, dx, dy in ((26, 30, "iron", 1.0, -0.55), (50, 70, "tin", 1.0, -0.95), (82, 126, "lead", 0.9, -1.35)):
        p = (x0 + s * (n + 0.5), y0 + s * (z + 0.5))
        assert KIND[(z, n)] == "stable"
        c.segment(p, (p[0] + dx, p[1] + dy), color=INK, width=0.8, layer=LABEL)
        words(c, p[0] + dx + 0.08, p[1] + dy, label, pos="right")


@figure("p10-02-chart-of-nuclides", size=(FULL, 3.42), aspect="auto", kind="map",
        alt="The map of 3386 nuclides in colours. A thin black band runs from the lower left to the upper right. Right of it lies a wide blue area with the letter beta minus, left of it a violet one with the letter epsilon. The upper end is mostly yellow, with the letter alpha.")
def chart(c):
    """P10, Chapter 2, fig:nls-chart."""
    page(c, FULL, 3.42)
    x0, y0, s = 0.95, 0.72, 0.0665
    whole(c, x0, y0, s, SQUARE)
    axes_of_map(c, x0, y0, s)
    x, y = 1.5, 6.95
    for k, (w, text) in enumerate((("stable", "lasts"), ("beta", r"$\beta^-$: a neutron becomes a proton"), ("capture", r"$\beta^+$, $\varepsilon$: a proton becomes a neutron"), ("alpha", r"$\alpha$: helium leaves"), ("rare", "something rarer"), ("none", "no way named"))):
        v = y - 0.46 * k
        box(c, x, v - 0.13, x + 0.26, v + 0.13, SQUARE[w])
        words(c, x + 0.42, v, text, pos="right")
    for z, n, letter in ((50, 90, r"$\beta^-$"), (75, 98, r"$\varepsilon$"), (90, 129, r"$\alpha$")):
        words(c, x0 + s * (n + 0.5), y0 + s * (z + 0.5), letter, size="Large")


@figure("p10-02-isotopes-isobars", size=(FULL, 2.55), aspect="auto", kind="map",
        alt="A piece of the map with 17 to 22 protons and 18 to 25 neutrons. Potassium-40 stands in it. A teal frame runs along its row, the isotopes of potassium. An orange line runs from titanium-40 in the upper left to chlorine-40 in the lower right, the isobars with mass number 40. At the right a small whole map with a frame at the place of the piece.")
def relatives(c):
    """P10, Chapter 2, fig:nls-relatives."""
    page(c, FULL, 2.55)
    s, win = 0.8, (17, 22, 18, 25)
    x0, y0 = 0.95, 0.95
    at = piece(c, x0, y0, s, win, colours=False)
    a, b = at(19, 18), at(19, 25)
    c.rounded_rect(a[0] - s / 2, a[1] - s / 2, b[0] + s / 2, b[1] + s / 2, 0.08, color=TEAL, width=2.2, layer=LABEL)
    for z in range(18, 23):
        assert (z, 40 - z) in GROUND
    p, q = at(22, 18), at(17, 23)
    d = 0.5 * s
    c.polygon([(p[0] - d, p[1]), (p[0], p[1] + d), (q[0] + d, q[1]), (q[0], q[1] - d)], color=RUST, width=2.0, layer=LABEL)
    words(c, x0 + 4 * s, 0.28, "neutrons")
    words(c, 0.3, y0 + 6 * s + 0.24, "protons", pos="right")
    u = x0 + 8 * s + 0.25
    words(c, u, at(19, 18)[1], "isotopes", pos="right", color=TEAL)
    words(c, u, at(17, 18)[1], "isobars", pos="right", color=RUST)
    small(c, 9.35, 2.0, 3.9, win)
    words(c, 11.3, 1.55, "the whole map")
    words(c, u, at(22, 18)[1], "black: lasts", pos="right")


def card_of(c, x, w, z, m, head, letter, life, energy, share):
    """One square, much enlarged, with its half-life, its way and its energy."""
    k = KIND[(z, m - z)]
    pale = k == "stable"
    y1 = 4.65
    c.polygon([(x, y1 - 2.0), (x + w, y1 - 2.0), (x + w, y1), (x, y1)], color=INK, fill=SQUARE[k], width=1.0)
    c.text((x + w / 2, y1 - 0.8), name(z, m), size="Large", color="white" if pale else INK, gap=0)
    if letter:
        c.text((x + w / 2, y1 - 1.55), letter, size="large", color=INK, gap=0)
    for j, text in enumerate((head, life, energy, share)):
        if text:
            words(c, x + w / 2, y1 - 2.4 - 0.52 * j, text)


@figure("p10-02-one-square", size=(FULL, 1.9), aspect="auto", kind="map",
        alt="Four large squares with words under them. Black, iron-56: it lasts. Blue with beta minus, carbon-14: 5700 years, 0.16 MeV. Violet with epsilon, beryllium-7: 53 days, 0.86 MeV. Yellow with alpha, radium-226: 1600 years, 4.87 MeV. The last three go this one way in 100 of 100 cases.")
def one_square(c):
    """P10, Chapter 2, fig:nls-one-square."""
    page(c, FULL, 1.9)
    q = {(6, 14): excess(6, 14) - excess(7, 14), (4, 7): excess(4, 7) - excess(3, 7), (88, 226): excess(88, 226) - excess(86, 222) - excess(2, 4)}
    assert [round(v, 3) for v in q.values()] == [0.156, 0.862, 4.871]
    rows = {k: GROUND[(k[0], k[1] - k[0])] for k in q}
    assert [round(float(rows[k]["half_life_s"]) / t, 3) for k, t in (((6, 14), 365.2422 * 86400), ((4, 7), 86400), ((88, 226), 365.2422 * 86400))] == [5700, 53.22, 1600], [float(rows[k]["half_life_s"]) for k in q]
    assert all(float(r["percent_1"]) == 100 for r in rows.values())
    w, g = 2.95, 0.42
    data = ((26, 56, "iron-56", "", "lasts", "", ""), (6, 14, "carbon-14", r"$\beta^-$", "5700 years", "0.16 MeV", r"share 100\%"),
            (4, 7, "beryllium-7", r"$\varepsilon$", "53 days", "0.86 MeV", r"share 100\%"), (88, 226, "radium-226", r"$\alpha$", "1600 years", "4.87 MeV", r"share 100\%"))
    for k, d in enumerate(data):
        card_of(c, 0.2 + k * (w + g), w, *d)


@figure("p10-02-check-find-the-square", size=(FULL, 2.12), aspect="auto", kind="map",
        alt="A piece of the map with 5 to 9 protons and 4 to 12 neutrons. Four squares carry letters. A lies at 6 protons and 6 neutrons, B at 7 and 7, C at 6 and 8, D at 8 protons and 11 neutrons.")
def find_square(c):
    """P10, Chapter 2, fig:nls-check-square."""
    page(c, FULL, 2.12)
    s, x0, y0 = 0.85, 2.9, 0.95
    marks = {(6, 6): "A", (7, 7): "B", (6, 8): "C", (8, 11): "D"}
    at = piece(c, x0, y0, s, (5, 9, 4, 12), names=False, colours=False, fill=lambda z, n: tint(RUST, 0.72) if (z, n) in marks else "#E5E7EB")
    for k, letter in marks.items():
        words(c, *at(*k), r"\textbf{" + letter + "}", size="large")
    words(c, x0 + 4.5 * s, 0.28, "neutrons")
    words(c, x0 - 0.55, y0 + 2.5 * s, "protons", pos="left")


@figure("p10-02-check-which-side", size=(FULL, 1.95), aspect="auto", kind="map",
        alt="Four pieces of the map, each with five rows and five columns. Black squares are nuclides that last. The letter A stands at 7 protons and 9 neutrons, right of the black squares. B stands at 11 and 11, left of the black square. C stands at 26 protons and 30 neutrons, on a black square. D stands at 55 protons and 82 neutrons, right of the black squares.")
def which_side(c):
    """P10, Chapter 2, fig:nls-check-side."""
    page(c, FULL, 1.95)
    s = 0.52
    for k, (letter, z, n) in enumerate((("A", 7, 9), ("B", 11, 11), ("C", 26, 30), ("D", 55, 82))):
        x0 = 0.62 + k * 3.35
        at = piece(c, x0, 1.0, s, (z - 2, z + 2, n - 2, n + 2), names=False, colours=False)
        words(c, *at(z, n), r"\textbf{" + letter + "}", color="white" if (z, n) in STABLE else RUST)
        x, y = at(z, n)
        c.polygon([(x - s / 2, y - s / 2), (x + s / 2, y - s / 2), (x + s / 2, y + s / 2), (x - s / 2, y + s / 2)], color=RUST, width=2.0, layer=LABEL)
        words(c, x0 + 2.5 * s, 0.32, "neutrons")
    words(c, 0.1, 3.95 + 0.22, "protons", pos="right")


@figure("p10-02-band-that-bends", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph of the neutrons for each proton against the number of protons, with 244 points. From helium to calcium most points lie between 1.0 and 1.2. Then they rise slowly to 1.5 at lead. Three open points for thorium and uranium follow at 1.6. A dashed line marks the ratio one.")
def bends(c):
    """P10, Chapter 2, fig:nls-band-bends."""
    page(c, FULL, 2.7)
    pl = Plot(c, (1.2, 1.2, 13.0, 6.1), (0, 95), (0, 1.8))
    pl.axes(range(0, 91, 10), (0, 0.5, 1, 1.5), "protons", "neutrons for each proton", fy="{:.1f}")
    pl.level(1)
    pl.dots([z for z, n in STABLE], [n / z for z, n in STABLE], r=1.1)
    far = ((90, 142), (92, 143), (92, 146))
    pl.rings([z for z, n in far], [n / z for z, n in far], r=1.8)
    for z, n, r in ((20, 20, 1.0), (26, 30, 1.15), (50, 70, 1.4), (82, 126, 1.54), (92, 146, 1.59)):
        assert round(n / z, 2) == r
    pl.text(60, 0.88, "as many neutrons as protons", color=GREY)
    for z, m, label, y in ((20, 40, "calcium-40", 0.72), (50, 120, "tin-120", 1.62), (82, 208, "lead-208", 1.72)):
        assert KIND[(z, m - z)] == "stable"
        pl.text(z, y, label)
        v = (m - z) / z
        a = 0.05 if y > v else -0.05
        c.segment(pl.at(z, y - 1.4 * a), pl.at(z, v + a), color=GREY, width=0.7)
    pl.text(95, 1.18, "thorium and uranium", pos="left")


@figure("p10-02-three-views-a-nucleus-too-rich", size=(FULL, 2.25), aspect="auto", kind="three-views",
        alt="Three cards. Left, a grey box with a round window, and on a line under it seven strokes at uneven distances, the clicks. In the middle, a cluster of 6 orange balls with plus signs and 8 pale balls, carbon-14. Right, four squares of the map: an arrow goes from carbon-14, blue, one step up and to the left to nitrogen-14, black.")
def three_views(c):
    """P10, Chapter 2, fig:nls-three-views."""
    page(c, FULL, 2.25)
    w, g, y0, y1 = 4.2, 0.36, 0.62, 5.6
    xs = [0.07 + k * (w + g) for k in range(3)]
    for x, t in zip(xs, ("what you notice", "what the nucleus has", "what the map says"), strict=True):
        card(c, x, y0, x + w, y1, color=PALE)
        words(c, x + w / 2, 0.28, t)
    x = xs[0]
    c.rounded_rect(x + 0.75, 3.0, x + 3.45, 4.95, 0.18, color=INK, fill="#E5E7EB", width=1.2)
    c.circle((x + 1.6, 3.97), 0.55, color=INK, fill="white", width=1.2)
    for r in (0.12, 0.27, 0.41):
        c.circle((x + 1.6, 3.97), r, color=GREY, width=0.7)
    c.rounded_rect(x + 2.45, 3.65, x + 3.15, 4.3, 0.06, color=INK, fill="white", width=0.9)
    words(c, x + 2.8, 3.97, "7")
    clicks = (0.5, 0.95, 1.12, 1.95, 2.3, 3.2, 3.55)
    c.segment((x + 0.35, 1.75), (x + 3.85, 1.75), color=GREY, width=0.9)
    for u in clicks:
        c.segment((x + u, 1.75), (x + u, 2.25), color=INK, width=1.6)
    words(c, x + w / 2, 1.3, "clicks in time")
    assert len(clicks) == 7
    x = xs[1]
    nucleus(c, x + w / 2, 3.75, 0.36, 14, 6)
    words(c, x + w / 2, 1.78, "6 protons, 8 neutrons:")
    words(c, x + w / 2, 1.3, "too many neutrons")
    x = xs[2]
    s = 1.25
    at = piece(c, x + 0.85, 2.3, s, (6, 7, 7, 8), ticks=False, letters=True)
    p, q = at(6, 8), at(7, 7)
    way(c, (p[0] - 0.36, p[1] + 0.36), (q[0] + 0.32, q[1] - 0.32), color="#C2410C", width=2.2, layer=LABEL)
    words(c, x + w / 2, 1.78, "one step up")
    words(c, x + w / 2, 1.3, "and to the left")
    assert KIND[(6, 8)] == "beta" and KIND[(7, 7)] == "stable"

