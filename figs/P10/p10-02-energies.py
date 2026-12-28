"""P10, Chapter 2: the figures with masses, energies and counts. All masses are read from data/P10/masses-2020, all half-lives and counts from data/P10/ground-states.
The parabolas, the wall and the straight line are models, and the word "model" stands beside them."""

from _nuclides import GROUND, KIND, MASS, SQUARE, STABLE, SYMBOL, binding, box, excess, name, small
from _p10_nls import ALPHA, BACK, BETA, CAPTURE, FILL, FINE, FULL, GREY, INK, LABEL, MARK, PALE, PROTON, RUST, STRUT, TEAL, Plot, ball, card, figure, lines, math, np, page, rect, tint, way, words

COLOURS = "real"
U = 931.49410242                         # one unit u in MeV, CODATA 2022
HE = excess(2, 4)
ALPHAS = ((92, 238), (90, 230), (92, 234), (88, 226), (84, 210), (86, 222), (84, 218), (84, 214))


def mass(z, m):
    """The mass of an atom in u."""
    return m + excess(z, m) / U


def q_alpha(z, m):
    return excess(z, m) - excess(z - 2, m - 4) - HE


@figure("p10-02-the-missing-mass", size=(FULL, 2.55), aspect="auto", kind="mechanism",
        alt="A balance with two pans. On the left pan, which hangs lower, stand two hydrogen atoms and two neutrons, 4.03298 u. On the right pan stands one helium atom, 4.00260 u. Between them the difference: 0.03038 u.")
def missing(c):
    """P10, Chapter 2, fig:nls-missing-mass."""
    page(c, FULL, 2.55)
    parts, whole = 2 * mass(1, 1) + 2 * mass(0, 1), mass(2, 4)
    assert (round(parts, 5), round(whole, 5), round(parts - whole, 5)) == (4.03298, 4.0026, 0.03038)
    x, y, a, d = 6.73, 5.75, 4.2, 0.35
    c.segment((x, 0.75), (x, y), color=INK, width=2.6, layer=BACK)
    c.segment((x - 1.1, 0.75), (x + 1.1, 0.75), color=INK, width=3.0)
    c.segment((x - a, y - d), (x + a, y + d), color=INK, width=2.4)
    c.circle((x, y), 0.13, color=INK, fill="white", width=1.4, layer=LABEL)
    for u, v, text in ((x - a, y - d, "the parts"), (x + a, y + d, "one helium atom")):
        low = v - 3.0
        for s in (-1.55, 1.55):
            c.segment((u, v), (u + s, low), color=GREY, width=0.9)
        c.path([(u - 1.75, low), (u - 1.4, low - 0.22), (u + 1.4, low - 0.22), (u + 1.75, low)], color=INK, width=1.8)
        words(c, u, low - 0.6, text)
        words(c, u, low - 1.1, f"{parts if u < x else whole:.5f} u")
    r = 0.27
    u, v = x - a, y - d - 3.0 + r
    for k, p in enumerate((True, True, False, False)):
        ball(c, u - 1.02 + 0.68 * k, v + 0.03, r, p)
    u, v = x + a, y + d - 3.0 + 0.03 + r
    for i, j, p in ((-r, 0, True), (r, 0, False), (-r, 2 * r, False), (r, 2 * r, True)):
        ball(c, u + i, v + j, r, p)
    card(c, x - 1.25, 2.75, x + 1.25, 4.05, color=RUST)
    words(c, x, 3.65, "missing:", color=RUST)
    words(c, x, 3.15, "0.03038 u", color=RUST)


@figure("p10-02-binding-curve", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Two graphs of the binding energy for each particle against the mass number. Above, from 0 to 240: the points rise steeply, with a peak at helium-4 at 7.07 MeV, are flat near 8.7 around mass number 60, and fall slowly to 7.57 at uranium-238. Below, the part from 40 to 80 between 8.5 and 8.8 MeV, with nickel-62 highest, iron-58 next and iron-56 close behind.")
def curve(c):
    """P10, Chapter 2, fig:nls-binding-curve."""
    page(c, FULL, 3.6)
    keys = STABLE + [(90, 142), (92, 143), (92, 146)]
    pts = sorted((z + n, binding(z, z + n), z) for z, n in keys)
    top = Plot(c, (1.1, 4.75, 13.1, 8.55), (0, 245), (0, 9.4))
    top.axes(range(0, 241, 40), (0, 2, 4, 6, 8), "", "binding energy for each particle, MeV")
    top.points([p[0] for p in pts], [p[1] for p in pts], color=PALE, width=0.8, layer=FILL)
    top.dots([p[0] for p in pts], [p[1] for p in pts], r=1.0)
    for z, m, dx, dy, pos in ((1, 2, 3, -0.05, "right"), (2, 4, 1.5, 1.0, "center"), (8, 16, 3, -1.1, "right"), (92, 238, 0, -1.0, "center")):
        top.text(m + dx, binding(z, m) + dy, name(z, m), pos=pos)
    assert [round(binding(z, m), 2) for z, m in ((1, 2), (2, 4), (92, 238), (92, 235), (26, 56))] == [1.11, 7.07, 7.57, 7.59, 8.79]
    low = Plot(c, (1.1, 1.15, 13.1, 3.65), (40, 80), (8.5, 8.84))
    low.axes(range(40, 81, 10), (8.5, 8.6, 8.7, 8.8), "mass number", "", fy="{:.1f}")
    part = [p for p in pts if 40 <= p[0] <= 80]
    low.dots([p[0] for p in part if p[1] >= 8.5], [p[1] for p in part if p[1] >= 8.5], r=1.6)
    order = sorted(part, key=lambda p: -p[1])[:3]
    assert [(p[2], p[0]) for p in order] == [(28, 62), (26, 58), (26, 56)]
    for z, m, dx, dy in ((28, 62, 0.4, 0.02), (26, 58, -0.4, 0.02), (26, 56, -0.6, 0.004)):
        low.text(m + dx, binding(z, m) + dy, name(z, m), pos="right" if dx > 0 else "left", color=RUST)
    low.dots([62, 58, 56], [binding(28, 62), binding(26, 58), binding(26, 56)], r=1.9, color=RUST)
    a, b = top.at(40, 0)[0], top.at(80, 0)[0]
    y0, y1 = top.at(0, 8.3)[1], top.at(0, 9.1)[1]
    c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], color=RUST, width=1.0, layer=LABEL)
    low.text(80, 8.55, "the framed part: the scale begins at 8.5 MeV", pos="left", color=RUST)


@figure("p10-02-join-or-split", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The curve of the binding energy for each particle, drawn as a line. A long teal arrow at the left goes up from hydrogen to helium, with the words joining, about 7 MeV. A short orange arrow goes from uranium-235 up and to the left to the middle of the curve, with the words splitting, about 0.9 MeV.")
def join_split(c):
    """P10, Chapter 2, fig:nls-join-or-split."""
    page(c, FULL, 2.75)
    keys = [k for k in STABLE if sum(k) != 3] + [(90, 142), (92, 143), (92, 146)]
    by = {}
    for z, n in keys:
        by[z + n] = max(by.get(z + n, 0), binding(z, z + n))
    pl = Plot(c, (1.0, 1.15, 13.1, 6.25), (0, 250), (0, 10))
    pl.axes(range(0, 241, 40), (0, 2, 4, 6, 8), "mass number", "binding energy for each particle, MeV")
    pl.points(sorted(by), [by[k] for k in sorted(by)], color=GREY, width=1.4)
    gain = (4 * excess(1, 1) - HE) / 4
    mid = np.mean([binding(z, z + n) for z, n in STABLE if 90 <= z + n <= 145])
    split = mid - binding(92, 235)
    assert 6.6 < gain < 6.8 and 0.88 < split < 0.96
    pl.dots([1, 4, 235, 118], [0, binding(2, 4), binding(92, 235), mid], r=2.4)
    way(c, pl.at(1.2, 0.35), pl.at(3.8, 6.75), color=TEAL, width=2.4, layer=LABEL)
    pl.text(9, 3.6, "joining: about 7 MeV", pos="right", color=TEAL)
    pl.text(9, 2.75, "for each particle", pos="right", color=TEAL)
    way(c, pl.at(233, 7.45), pl.at(121, 8.2), color=RUST, width=2.4, layer=LABEL)
    pl.text(178, 6.6, "splitting: about 0.9 MeV", color=RUST)
    pl.text(178, 5.75, "for each particle", color=RUST)
    pl.text(60, 9.4, "the top")


@figure("p10-02-million-times-fire", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="A scale from one electronvolt to one thousand million electronvolts, each step a factor of ten. Four marks stand on it: a carbon atom burns, 4.1 eV. A uranium nucleus throws out helium, 4.27 million eV. Four hydrogen atoms become helium, 26.7 million eV. A heavy nucleus splits, about 200 million eV.")
def million(c):
    """P10, Chapter 2, fig:nls-million."""
    page(c, FULL, 2.35)
    pl = Plot(c, (0.6, 1.1, 13.0, 5.8), (0, 9), (0, 4))
    for k in range(10):
        x = pl.at(k, 0)[0]
        c.segment((x, 1.1), (x, 5.8), color=PALE, width=0.6, layer=FILL)
        c.text((x, 0.75), STRUT + f"10$^{{{k}}}$", size=FINE, tick=True)
    c.segment((0.6, 1.1), (13.0, 1.1), color=INK, width=0.9)
    words(c, 6.8, 0.28, "energy in eV")
    burn = 393.51e3 / 6.02214076e23 / 1.602176634e-19
    rows = (("a carbon atom burns: 4.1 eV", burn, INK, "right"), ("uranium-238 throws out helium: 4.27 MeV", q_alpha(92, 238) * 1e6, ALPHA, "left"),
            ("four hydrogen atoms become helium: 26.7 MeV", (4 * excess(1, 1) - HE) * 1e6, TEAL, "left"), ("a heavy nucleus splits: about 200 MeV", 200e6, RUST, "left"))
    assert [f"{r[1]:.3g}" for r in rows] == ["4.08", "4.27e+06", "2.67e+07", "2e+08"]
    for k, (text, e, color, pos) in enumerate(rows):
        x, y = pl.at(math.log10(e), 3.5 - k)
        c.segment((0.6, y), (x, y), color=tint(color, 0.45), width=3.0, layer=FILL)
        c.circle((x, y), 0.13, color=color, fill=color, layer=MARK)
        words(c, x + 0.25 if pos == "right" else x, y if pos == "right" else y + 0.42, text, pos=pos, color=color)


@figure("p10-02-check-glue-from-masses", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="Three cards with masses. Hydrogen-1 has 1.00782503 u, the neutron 1.00866492 u, oxygen-16 15.99491462 u.")
def check_glue(c):
    """P10, Chapter 2, fig:nls-check-glue."""
    page(c, FULL, 1.5)
    for k, (text, m, form) in enumerate((("hydrogen-1", mass(1, 1), "1.00782503"), ("neutron", mass(0, 1), "1.00866492"), ("oxygen-16", mass(8, 16), "15.99491462"))):
        assert f"{m:.8f}" == form
        x = 0.1 + k * 4.5
        card(c, x, 0.25, x + 4.2, 3.55)
        words(c, x + 2.1, 0.75, form + " u", size="large")
        if k < 2:
            ball(c, x + 2.1, 2.3, 0.4, k == 0)
        words(c, x + 2.1, 1.4, text)
    x = 0.1 + 9.0 + 2.1
    for i in range(4):
        for j in range(4):
            ball(c, x - 0.54 + 0.36 * i, 1.95 + 0.36 * j, 0.18, (i + j) % 2 == 0, sign=True)


def isobars(c, m, zs, frame, ys, yticks, zlabel="protons", colour=lambda z: INK, r=2.2):
    """The mass excess of a row of isobars against the number of protons. Returns the plot."""
    pl = Plot(c, frame, (zs[0] - 0.7, zs[-1] + 0.7), ys)
    pl.axes(zs, yticks, zlabel, "mass excess, MeV")
    for z in zs:
        assert MASS[(z, m - z)]["estimated"] == "no"
        pl.dots([z], [excess(z, m)], r=r, color=colour(z))
    return pl


@figure("p10-02-parabola-of-mass-99", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="The mass excess of eight nuclides with mass number 99 against the number of protons, 40 to 47. The points lie near a grey parabola, the model. Ruthenium-99 with 44 protons is the lowest at minus 87.6 MeV. Blue arrows with beta minus lead to it from the left, violet ones with epsilon from the right.")
def mass_99(c):
    """P10, Chapter 2, fig:nls-mass-99."""
    page(c, FULL, 3.1)
    zs = range(40, 48)
    pl = isobars(c, 99, list(zs), (1.5, 1.2, 13.0, 7.2), (-90, -74), (-90, -86, -82, -78, -74), r=2.6)
    e = [excess(z, 99) for z in zs]
    a, b, d = np.polyfit(np.array(zs) - 44, e, 2)
    pl.curve(lambda z: a * (z - 44) ** 2 + b * (z - 44) + d, color="#B4BAC4", width=1.6)
    assert min(zs, key=lambda z: excess(z, 99)) == 44 and KIND[(44, 55)] == "stable"
    text = [round(excess(z, 99), 3) for z in range(40, 47)]
    assert text == [-77.617, -82.335, -85.97, -87.328, -87.625, -85.585, -82.183]
    for z in zs:
        dy = -0.95 if z in (43, 44) else -0.35
        dx = 0 if z in (43, 44) else (-0.14 if z < 44 else 0.14)
        pl.text(z + dx, excess(z, 99) + dy, name(z, 99), pos="center" if not dx else ("left" if z < 44 else "right"), color=INK)
    for p, q in ((40, 41), (41, 42), (42, 43), (43, 44), (47, 46), (46, 45), (45, 44)):
        s, t = pl.at(p, excess(p, 99)), pl.at(q, excess(q, 99))
        n = math.dist(s, t)
        g = 0.2
        o = 0.28
        ux, uy = (t[0] - s[0]) / n, (t[1] - s[1]) / n
        side = 1 if q > p else -1
        nx, ny = -uy * side * o, ux * side * o
        way(c, (s[0] + g * ux + nx, s[1] + g * uy + ny), (t[0] - g * ux + nx, t[1] - g * uy + ny), color=BETA if q > p else CAPTURE, width=1.8)
    pl.text(41.7, -80.5, r"$\beta^-$", color=BETA, size="large")
    pl.text(45.55, -80.5, r"$\beta^+$, $\varepsilon$", color=CAPTURE, size="large")
    pl.text(43.6, -76.2, "grey curve: a model", color=GREY)


@figure("p10-02-potassium-goes-both-ways", size=(FULL, 2.55), aspect="auto", kind="energy-profile",
        alt="Three levels. Potassium-40 in the middle is the highest. A violet arrow goes down to the left to argon-40, the lowest: 10.7 percent, 1.50 MeV. A blue arrow goes down to the right to calcium-40: 89.3 percent, 1.31 MeV. Calcium-40 lies 0.19 MeV above argon-40.")
def potassium(c):
    """P10, Chapter 2, fig:nls-potassium."""
    page(c, FULL, 2.55)
    pl = Plot(c, (1.5, 0.95, 13.1, 5.75), (17.4, 20.6), (-35.4, -33.2))
    pl.axes((), (-35, -34.5, -34, -33.5), "", "mass excess, MeV", fy="{:.1f}")
    e = {z: excess(z, 40) for z in (18, 19, 20)}
    assert [round(e[19] - e[z], 2) for z in (18, 20)] == [1.5, 1.31] and round(e[20] - e[18], 2) == 0.19
    row = GROUND[(19, 21)]
    share = {row["way_1"][:2]: float(row["percent_1"]), row["way_2"][:2]: float(row["percent_2"])}
    assert round(share["B-"], 1) == 89.3 and round(share["EC"], 1) == 10.7
    for z, height in e.items():
        x, y = pl.at(z, height)
        c.segment((x - 1.0, y), (x + 1.0, y), color=INK, width=2.4)
        words(c, x, y + 0.32 if z == 19 else y - 0.32, {18: "argon-40", 19: "potassium-40", 20: "calcium-40"}[z])
    p = pl.at(19, e[19])
    a, b = pl.at(18, e[18]), pl.at(20, e[20])
    way(c, (p[0] - 0.8, p[1] - 0.1), (a[0] + 0.55, a[1] + 0.12), color=CAPTURE, width=2.2)
    way(c, (p[0] + 0.8, p[1] - 0.1), (b[0] - 0.55, b[1] + 0.12), color=BETA, width=2.2)
    lines(c, 4.75, 4.45, (r"$\varepsilon$, 10.7\%", "1.50 MeV"), pos="left", color=CAPTURE)
    lines(c, 10.05, 4.45, (r"$\beta^-$, 89.3\%", "1.31 MeV"), pos="right", color=BETA)
    for z, t in ((18, "18 protons"), (19, "19 protons"), (20, "20 protons")):
        words(c, pl.at(z, 0)[0], 0.5, t)


@figure("p10-02-check-which-way", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The mass excess of seven isobars with mass number 61 against the number of protons, 25 to 31. The values fall from minus 51.7 MeV for manganese over iron and cobalt to minus 64.2 for nickel, and rise over copper and zinc to minus 47.1 for gallium. The point of cobalt-61, with 27 protons, is marked with a ring.")
def check_way(c):
    """P10, Chapter 2, fig:nls-check-way."""
    page(c, FULL, 2.7)
    pl = isobars(c, 61, list(range(25, 32)), (1.5, 1.2, 13.0, 6.1), (-66, -44), (-65, -60, -55, -50, -45), r=2.4)
    for z in range(25, 32):
        left = z < 28
        pl.text(z + (0 if z == 28 else -0.15 if left else 0.15), excess(z, 61) + (1.5 if z == 28 else -0.6), SYMBOL[z], pos="center" if z == 28 else "left" if left else "right")
    c.circle(pl.at(27, excess(27, 61)), 0.22, color=RUST, width=2.2, layer=LABEL)


@figure("p10-02-problem-mass-137", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The mass excess of seven isobars with mass number 137 against the number of protons, 53 to 59: iodine minus 76.4 MeV, xenon minus 82.4, caesium minus 86.5, barium minus 87.7, lanthanum minus 87.1, cerium minus 85.9, praseodymium minus 83.2.")
def problem_137(c):
    """P10, Chapter 2, fig:nls-problem-137."""
    page(c, FULL, 2.7)
    pl = isobars(c, 137, list(range(53, 60)), (1.5, 1.2, 13.0, 6.1), (-89, -75), (-88, -84, -80, -76), r=2.4)
    for y in (-88, -84, -80, -76):
        pl.level(y, color=PALE, width=0.6, dash="solid")
    for z in range(53, 60):
        up = z in (56, 57)
        pl.text(z + (0 if up else -0.15 if z < 56 else 0.15), excess(z, 137) + (0.9 if up else -0.4), SYMBOL[z], pos="center" if up else "left" if z < 56 else "right")


@figure("p10-02-helium-leaves", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Six bars for pieces that could leave uranium-238. Five point downward: a neutron 6.15 MeV, a proton 7.51, hydrogen-2 11.16, hydrogen-3 9.93 and helium-3 11.64 MeV, all to be paid. Only helium-4 points upward, with 4.27 MeV set free.")
def leaves(c):
    """P10, Chapter 2, fig:nls-helium-leaves."""
    page(c, FULL, 2.6)
    pieces = (("neutron", 0, 1, -6.15), ("proton", 1, 1, -7.51), ("hydrogen-2", 1, 2, -11.16), ("hydrogen-3", 1, 3, -9.93), ("helium-3", 2, 3, -11.64), ("helium-4", 2, 4, 4.27))
    pl = Plot(c, (1.0, 0.25, 13.2, 6.0), (0, 6), (-13.4, 6.6))
    pl.axes((), (-10, -5, 0, 5), "", "energy set free, MeV", zero=True, bottom=False)
    for k, (text, z, m, q) in enumerate(pieces):
        v = excess(92, 238) - excess(z, m) - excess(92 - z, 238 - m)
        assert round(v, 2) == q, (text, v)
        x0, y = pl.at(k + 0.22, q)
        x1, base = pl.at(k + 0.78, 0)
        color = SQUARE["alpha"] if q > 0 else "#C3C9D2"
        rect(c, x0, min(y, base), x1, max(y, base), fill=color, width=0.9)
        pl.text(k + 0.5, q + (1.0 if q > 0 else -1.0), f"+{q}" if q > 0 else f"$-${-q:.2f}")
        pl.text(k + 0.5, -1.0 if q > 0 else 1.0, text)


@figure("p10-02-recoil", size=(FULL, 1.75), aspect="auto", kind="mechanism",
        alt="A large grey ball, lead-206, and a small yellow ball, helium-4. A very short arrow points from the lead to the left, and a long yellow arrow from the helium to the right. The long arrow is 51 times as long as the short one.")
def recoil(c):
    """P10, Chapter 2, fig:nls-recoil."""
    page(c, FULL, 1.75)
    ratio = mass(82, 206) / mass(2, 4)
    assert 51 < ratio < 51.6
    y, short = 2.6, 0.175
    c.circle((2.0, y), 0.95, color=INK, fill="#C3C9D2", width=1.3)
    words(c, 2.0, y, name(82, 206), size="large")
    c.segment((1.02, y), (1.02 - short, y), color=RUST, width=5.0)
    x = 3.7
    c.circle((x, y), 0.27, color=INK, fill=SQUARE["alpha"], width=1.2)
    words(c, x, y + 0.62, name(2, 4))
    c.arrow((x + 0.33, y), (x + 0.33 + short * ratio, y), color=RUST, width=2.6)
    words(c, x + 4.8, y + 0.42, "speed of the helium", color=RUST)
    words(c, 0.1, 1.1, "speed of the lead", pos="right", color=RUST)
    c.segment((0.93, 1.35), (0.93, y - 0.2), color=RUST, width=0.7)
    words(c, 8.7, 1.1, r"before: $^{210}$Po at rest")
    words(c, 6.73, 0.4, "the light piece is 51 times as fast")


@figure("p10-02-through-the-wall", size=(FULL, 2.95), aspect="auto", kind="energy-profile",
        alt="Two graphs of the energy of a helium nucleus against the distance from the middle of the large nucleus. In both a high wall begins near 9.5 fm and falls with the distance. Left, for uranium-238, the energy line at 4.27 MeV crosses the wall from 9.6 to 60.7 fm. Right, for polonium-214, the line at 7.83 MeV crosses it only from 9.3 to 30.1 fm. The word model stands at both.")
def wall(c):
    """P10, Chapter 2, fig:nls-wall."""
    page(c, FULL, 2.95)
    k = 1.43996                                                               # e squared over 4 pi epsilon zero, MeV fm
    for x0, z, m, r, text, thick, high in ((1.0, 92, 238, 9.6, "uranium-238", 51, 27.0), (7.9, 84, 214, 9.3, "polonium-214", 21, 25.4)):
        q = q_alpha(z, m)
        b = 2 * (z - 2) * k
        assert round(b / r, 1) == high and round(b / q - r) == thick, (b / r, b / q - r)
        pl = Plot(c, (x0, 1.2, x0 + 5.4, 6.6), (0, 72), (-4, 31))
        pl.axes((0, 20, 40, 60), (0, 10, 20, 30), "distance, fm", "energy, MeV" if x0 < 2 else "")
        d = np.linspace(r, 72, 200)
        c.path([pl.at(r, -4), pl.at(r, b / r), *[pl.at(u, b / u) for u in d[1:]], pl.at(72, 0), pl.at(72, -4)], color=None, fill=tint(GREY, 0.82), closed=True)
        c.path([pl.at(0, -3), pl.at(r, -3), pl.at(r, b / r), *[pl.at(u, b / u) for u in d[1:]]], color=INK, width=1.6)
        pl.level(q, 0, r, color=ALPHA, width=2.2, dash="solid")
        pl.level(q, b / q, 72, color=ALPHA, width=2.2, dash="solid")
        s, t = pl.at(r, q), pl.at(b / q, q)
        c.path([s, t], color=RUST, width=1.8, arrow="<->", layer=LABEL)
        c.circle(pl.at(r / 2, q), 0.15, color=INK, fill=SQUARE["alpha"], width=1.0, layer=LABEL)
        pl.text((r + b / q) / 2 if thick > 30 else 30, q - 2.3 if thick > 30 else q - 2.6, f"{thick} fm", color=RUST)
        pl.text(71, 28.5, text, pos="left")
        pl.text(71, 25.2, f"{q:.2f} MeV", pos="left", color=ALPHA)
        pl.text(71, 21.9, "model", pos="left", color=GREY)


@figure("p10-02-energy-and-half-life", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The half-life in seconds on a scale of powers of ten against the energy in MeV for eight alpha emitters. The points fall from ten to the 17 at 4.27 MeV for uranium-238 to less than ten to the minus 3 at 7.83 MeV for polonium-214. A dashed straight line, a model, runs through them, and most points lie a little beside it.")
def energy_time(c):
    """P10, Chapter 2, fig:nls-energy-time."""
    page(c, FULL, 3.0)
    q = [q_alpha(z, m) for z, m in ALPHAS]
    t = [math.log10(float(GROUND[(z, m - z)]["half_life_s"])) for z, m in ALPHAS]
    assert [round(v, 3) for v in q] == [4.27, 4.77, 4.858, 4.871, 5.408, 5.59, 6.115, 7.834] and [round(v, 1) for v in t] == [17.1, 12.4, 12.9, 10.7, 7.1, 5.5, 2.3, -3.8]
    a, b = np.polyfit(q, t, 1)
    assert round(a, 2) == -5.81 and round(b, 1) == 39.8
    pl = Plot(c, (1.4, 1.2, 13.0, 6.75), (3.8, 8.2), (-6, 19))
    pl.axes((4, 5, 6, 7, 8), (), "energy set free, MeV", "half-life, s")
    for y in range(-5, 19, 5):
        c.segment((1.31, pl.at(5, y)[1]), (1.4, pl.at(4, y)[1]), color="ink", width=0.6)
        c.text((1.24, pl.at(4, y)[1]), f"10$^{{{y}}}$", pos="left", gap=0, size=FINE, tick=True)
    pl.points([3.9, 7.85], [a * 3.9 + b, a * 7.85 + b], color=GREY, width=1.3, dash="dashed")
    pl.dots(q, t, r=2.4, color=ALPHA)
    names = ("uranium-238", "thorium-230", "uranium-234", "radium-226", "polonium-210", "radon-222", "polonium-218", "polonium-214")
    spots = ((0.07, 0.2, "right"), (-0.07, -1.0, "left"), (0.07, 0.5, "right"), (-0.07, -1.4, "left"), (-0.07, -0.3, "left"), (-0.07, -0.3, "left"), (-0.07, -0.3, "left"), (0, 1.5, "center"))
    for k, text in enumerate(names):
        pl.text(q[k] + spots[k][0], t[k] + spots[k][1], text, pos=spots[k][2])
    pl.text(6.7, 7.5, "dashed line: a model", color=GREY)


@figure("p10-02-even-and-odd", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Four fields of small squares, one square for each stable nuclide. Both numbers even: 140. Protons even and neutrons odd: 52. Protons odd and neutrons even: 48. Both odd: 4.")
def even_odd(c):
    """P10, Chapter 2, fig:nls-even-odd."""
    page(c, FULL, 2.45)
    n = {(i, j): sum(z % 2 == i and m % 2 == j for z, m in STABLE) for i in (0, 1) for j in (0, 1)}
    assert n == {(0, 0): 140, (0, 1): 52, (1, 0): 48, (1, 1): 4}
    s = 0.27
    for (i, j), count in n.items():
        x, y = 3.0 + 6.0 * j, 5.35 - 3.35 * i
        color = {0: INK, 1: "#8A94A6", 2: RUST}[i + j]
        for k in range(count):
            u, v = x + s * (k % 14), y - s * (k // 14)
            box(c, u, v - s, u + s, v, color, color="white", width=0.8)
        rows = math.ceil(count / 14)
        words(c, x + s * 14 + 0.2 if rows > 1 else x + s * count + 0.2, y - s * rows / 2, str(count), pos="right", size="large")
    for j, text in enumerate(("neutrons even", "neutrons odd")):
        words(c, 3.0 + 6.0 * j + 7 * s, 5.8, text)
    for i, text in enumerate(("protons even", "protons odd")):
        words(c, 2.75, 5.35 - 3.35 * i - (1.35 if i == 0 else 0.55), text, pos="left")


@figure("p10-02-two-parabolas-of-64", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The mass excess of five isobars with mass number 64 against the number of protons, 27 to 31. Two grey parabolas, a model, lie one above the other. Nickel-64 and zinc-64 lie on the lower one. Cobalt, copper and gallium lie on the upper one. From copper-64 a violet arrow goes down to nickel and a blue one down to zinc.")
def two_parabolas(c):
    """P10, Chapter 2, fig:nls-two-parabolas."""
    page(c, FULL, 3.0)
    zs = [27, 28, 29, 30, 31]
    pl = isobars(c, 64, zs, (1.5, 1.2, 13.0, 6.85), (-70, -57), (-68, -64, -60), colour=lambda z: RUST if z % 2 else INK, r=2.6)
    four = zs[1:]
    m = [[(z - 29) ** 2, z - 29, 1, 1 if z % 2 else -1] for z in four]
    a, b, d, g = np.linalg.solve(np.array(m, float), [excess(z, 64) for z in four])
    assert round(a, 3) == 1.374 and round(g, 3) == 1.251 and round(29 - b / 2 / a, 2) == 28.8
    for sign, color in ((1, tint(RUST, 0.45)), (-1, "#9CA3AF")):
        zz = [z for z in np.linspace(26.35, 31.65, 200) if a * (z - 29) ** 2 + b * (z - 29) + d + sign * g < -57.3]
        pl.points(zz, [a * (z - 29) ** 2 + b * (z - 29) + d + sign * g for z in zz], color=color, width=1.5)
    for z in zs:
        dx, dy = {27: (0.14, 0.2), 28: (-0.12, -0.7), 29: (0, 0.85), 30: (0.12, -0.7), 31: (-0.14, 0.2)}[z]
        pl.text(z + dx, excess(z, 64) + dy, name(z, 64), pos="center" if not dx else "right" if dx > 0 else "left")
    p = pl.at(29, excess(29, 64))
    for z, color, text in ((28, CAPTURE, r"$\varepsilon$"), (30, BETA, r"$\beta^-$")):
        q = pl.at(z, excess(z, 64))
        n = math.dist(p, q)
        ux, uy = (q[0] - p[0]) / n, (q[1] - p[1]) / n
        way(c, (p[0] + 0.18 * ux, p[1] + 0.18 * uy), (q[0] - 0.18 * ux, q[1] - 0.18 * uy), color=color, width=2.0, layer=LABEL)
        words(c, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 0.45, text, color=color)
    assert round(excess(30, 64) - excess(28, 64), 1) == 1.1
    pl.text(29, -58.6, "both numbers odd", color=RUST)
    pl.text(29, -69.1, "both numbers even")
    pl.text(29, -60.0, "curves: a model", color=GREY)


@figure("p10-02-ten-kinds-of-tin", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="A bar for each element from 1 to 82 protons shows its number of stable isotopes. The dark bars of even numbers go up to seven and eight, and tin with 50 protons has ten. The light bars of odd numbers are one or two high. At 43 and 61 there is no bar.")
def tin(c):
    """P10, Chapter 2, fig:nls-tin."""
    page(c, FULL, 2.55)
    count = {z: sum(k[0] == z for k in STABLE) for z in range(1, 83)}
    assert count[50] == 10 == max(count.values()) and [z for z in count if not count[z]] == [43, 61] and sum(count.values()) == 244
    odd = [count[z] for z in count if z % 2 and count[z]]
    assert odd.count(1) == 26 and odd.count(2) == 13 and len(odd) == 39 and [z for z in count if z % 2 == 0 and count[z] == 1] == [4]
    pl = Plot(c, (0.9, 1.2, 13.2, 5.75), (0, 83), (0, 11))
    pl.axes(range(0, 81, 10), (0, 2, 4, 6, 8, 10), "protons", "stable isotopes")
    for z, n in count.items():
        x0, y0 = pl.at(z - 0.42, 0)
        x1, y1 = pl.at(z + 0.42, n)
        if n:
            rect(c, x0, y0, x1, y1, color=None, fill=INK if z % 2 == 0 else "#E2A07C")
    pl.text(52, 9.9, "tin, 10", pos="right")
    for z, text in ((43, "technetium"), (61, "promethium")):
        c.segment(pl.at(z, 0.25), pl.at(z, 7.2), color=RUST, width=0.8, dash="dashed")
        pl.text(z, 7.7, text, color=RUST)


@figure("p10-02-summary-the-valley", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="Four cards. First, the map with its black band. Second, the curve of the binding energy with its top near mass number 60. Third, a valley with a ball at the bottom, a blue arrow down from the left and a violet one from the right. Fourth, two bars of the stable nuclides: 140 with both numbers even, 4 with both odd.")
def summary(c):
    """P10, Chapter 2, fig:nls-summary."""
    page(c, FULL, 3.5)
    w, h = 6.6, 4.3
    spots = ((0.07, h + 0.24), (0.07 + w + 0.12, h + 0.24), (0.07, 0.08), (0.07 + w + 0.12, 0.08))
    heads = ("the band bends to the neutrons", "iron and nickel at the top", "one step to each side", "pairs lie low")
    for (x, y), t in zip(spots, heads, strict=True):
        card(c, x, y, x + w, y + h - 0.02, color=PALE)
        words(c, x + w / 2, y + 0.32, t)
    x, y = spots[0]
    small(c, x + 0.75, y + 0.72, 5.0, (0, -1, 0, -1), colour="white")
    x, y = spots[1]
    pl = Plot(c, (x + 0.5, y + 1.1, x + w - 0.3, y + h - 0.45), (0, 245), (0, 9.5))
    pl.axes((), (), "", "")
    keys = sorted(STABLE + [(90, 142), (92, 143), (92, 146)], key=lambda k: (sum(k), k))
    pl.dots([sum(k) for k in keys], [binding(k[0], sum(k)) for k in keys], r=0.8)
    way(c, pl.at(10, 1.2), pl.at(26, 6.4), color=TEAL, width=2.0)
    way(c, pl.at(228, 6.6), pl.at(150, 7.3), color=RUST, width=2.0)
    pl.text(30, 3.4, "join", pos="right", color=TEAL)
    pl.text(190, 5.6, "split", color=RUST)
    x, y = spots[2]
    f = [(x + 0.6 + 5.4 * s, y + 1.0 + 2.6 * (2 * s - 1) ** 2) for s in np.linspace(0, 1, 100)]
    c.path(f, color=INK, width=1.6)
    c.circle((x + 3.3, y + 1.28), 0.26, color=INK, fill=PROTON, width=1.1, layer=MARK)
    way(c, (x + 1.55, y + 3.15), (x + 2.5, y + 1.75), color=BETA, width=2.0)
    way(c, (x + 5.05, y + 3.15), (x + 4.1, y + 1.75), color=CAPTURE, width=2.0)
    words(c, x + 2.45, y + 2.75, r"$\beta^-$", color=BETA, size="large")
    words(c, x + 4.0, y + 2.75, r"$\beta^+$, $\varepsilon$", color=CAPTURE, size="large")
    x, y = spots[3]
    for k, (text, n) in enumerate((("both even", 140), ("both odd", 4))):
        v = y + 2.95 - 1.15 * k
        rect(c, x + 2.1, v - 0.3, x + 2.1 + 3.4 * n / 140, v + 0.3, fill=INK if k == 0 else RUST, color=None)
        words(c, x + 1.95, v, text, pos="left")
        words(c, x + 2.25 + 3.4 * n / 140, v, str(n), pos="right")
