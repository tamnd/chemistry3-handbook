"""P10, Chapter 10: technetium, its excited state, its states of oxidation, its cages, and the way to the hospital. Half-lives and energies come from
data/P10/making-nuclei. The coefficients of attenuation are those of NIST, read between the lines of the table on a scale of powers of ten."""

from _p10_mkn import BACK, BETA, DAUGHTER, FILL, FULL, GAMMA, GREY, HALF_MO, HALF_TC, INK, L1, L2, MARK, MOTHER, PALE, ROWS, SHARE, WATER, Plot, box, card, daughter, figure, heap, ion, lines, math, mother, np, page, proton, rect, tint, way, words

# mass attenuation, cm2/g, at five energies in keV: water and lead (NIST, X-ray mass attenuation coefficients, read on 2026-12-28)
KEV = (100, 150, 500, 600, 800)
NIST_WATER = (0.1707, 0.1505, 0.09687, 0.08956, 0.07865)
NIST_LEAD = (5.549, 2.014, 0.1614, 0.1248, 0.08870)


def passes(kev, water=0.0, lead=0.0):
    """The share of photons that goes straight through so many cm of water and of lead."""
    k = np.log(np.asarray(kev, float))
    w, p = (np.exp(np.interp(k, np.log(KEV), np.log(v))) for v in (NIST_WATER, NIST_LEAD))
    return np.exp(-w * 1.0 * water - p * 11.35 * lead)


assert round(float(passes(140.5, water=10)), 2) == 0.22 and round(float(passes(140.5, lead=0.1)), 3) == 0.068
assert round(float(passes(511, water=10)), 2) == 0.38 and round(float(passes(511, lead=0.1)), 2) == 0.84


@figure("p10-10-excited-for-six-hours", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="A scheme of levels. Molybdenum-99 stands high on the left. A thick arrow marked beta leads to the step of technetium-99 at 142.7 keV, spin one half, half-life 6 hours. From there a step of 2.2 keV goes to a level at 140.5 keV, spin seven halves, and a gamma ray of 140.5 keV goes to the ground state, spin nine halves, half-life 211,000 years. A last beta decay leads to stable ruthenium-99.")
def excited(c):
    """P10, Chapter 10, fig:mkn-excited. The step of 2.2 keV is drawn far too large."""
    page(c, FULL, 3.5)
    assert abs(float(ROWS["technetium-99m"]["level_keV"]) - 142.7) < 0.05

    def level(x0, x1, y, color):
        c.segment((x0, y), (x1, y), color=color, width=2.4)

    level(0.4, 3.2, 8.0, MOTHER)
    words(c, 1.8, 8.4, "molybdenum-99")
    words(c, 1.8, 7.55, "66 hours", color=GREY)
    level(5.0, 9.6, 5.9, DAUGHTER)
    level(5.0, 9.6, 5.1, INK)
    level(5.0, 9.6, 2.5, INK)
    way(c, (3.2, 7.9), (5.0, 6.05), color=BETA, width=2.6)
    words(c, 4.35, 7.3, "$\\beta$, most of it", color=BETA, pos="right")
    way(c, (6.1, 5.9), (6.1, 5.18), color=GREY, width=1.6)
    words(c, 6.3, 5.5, "2.2 keV", color=GREY, pos="right")
    way(c, (7.4, 5.1), (7.4, 2.6), color=GAMMA, width=2.4)
    words(c, 7.65, 3.8, "$\\gamma$, 140.5 keV", color=GAMMA, pos="right")
    words(c, 9.9, 6.1, "142.7 keV, spin 1/2", pos="right")
    words(c, 9.9, 5.65, "\\textbf{6 hours}", pos="right", color=DAUGHTER)
    words(c, 9.9, 5.1, "140.5 keV, spin 7/2", pos="right")
    words(c, 9.9, 2.7, "ground, spin 9/2", pos="right")
    words(c, 9.9, 2.25, "\\textbf{211,000 years}", pos="right")
    words(c, 5.0, 2.95, "technetium-99", pos="right")
    words(c, 5.0, 6.3, "technetium-99m", pos="right", color=DAUGHTER)
    way(c, (9.0, 2.4), (10.4, 1.0), color=BETA, width=2.0)
    words(c, 9.35, 1.55, "$\\beta$", color=BETA, pos="left")
    level(10.4, 13.0, 0.9, GREY)
    words(c, 11.7, 0.5, "ruthenium-99, stable")
    lines(c, 0.2, 1.6, ("Heights are not to scale:", "the small step is drawn", "too large."), color=GREY)


@figure("p10-10-empty-square-43", size=(FULL, 2.7), aspect="auto", kind="map",
        alt="Three rows of boxes for the mass numbers 94 to 102. Ruthenium, above, has stable nuclei at 96, 98, 99, 100, 101, 102. Molybdenum, below, has them at 94, 95, 96, 97, 98 and nearly at 100. The row of technetium in the middle is empty.")
def empty(c):
    """P10, Chapter 10, fig:mkn-empty-square. Protons up, mass number to the right."""
    page(c, FULL, 2.7)
    x0, s = 4.3, 1.0
    rows = ((4.9, "44", "ruthenium", {96, 98, 99, 100, 101, 102}, GREY), (3.4, "43", "technetium", set(), DAUGHTER), (1.9, "42", "molybdenum", {94, 95, 96, 97, 98, 100}, MOTHER))
    assert rows[0][3] | rows[2][3] == set(range(94, 103))
    for y, z, name, have, color in rows:
        words(c, 0.5, y, "\\textbf{" + z + "}", color=color)
        words(c, 1.0, y, name, color=color, pos="right")
        for a in range(94, 103):
            x = x0 + s * (a - 94)
            on = a in have
            rect(c, x - 0.42, y - 0.55, x + 0.42, y + 0.55, color=color if on else "#C5CAD3", fill=tint(color, 0.55) if on else "white", width=1.2 if on else 0.8)
            if on:
                words(c, x, y, str(a) + ("*" if name == "molybdenum" and a == 100 else ""))
    words(c, 0.3, 6.2, "protons", pos="right", color=GREY)
    words(c, 8.3, 6.2, "mass number, protons and neutrons together", color=GREY)
    words(c, 4.0, 0.7, "* half-life $7 \\times 10^{18}$ years, as good as stable", pos="right", color=GREY)


def oxygens(c, x, y, spots, r=0.2, d=0.62):
    for a in spots:
        u, v = x + d * math.cos(math.radians(a)), y + d * math.sin(math.radians(a))
        c.segment((x, y), (u, v), color="#4B5563", width=2.2)
        c.circle((u, v), r, color="#8F2F2F", fill="#E8A5A5", width=0.9, layer=MARK)


def tc(c, x, y, r=0.25):
    c.circle((x, y), r, color=DAUGHTER, fill=DAUGHTER, width=0.9, layer=MARK)


@figure("p10-10-states-of-technetium", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Four steps that go down from left to right. At +7 a technetium with four oxygens and one negative charge, pertechnetate. At +5 a technetium with one oxygen above and four arms of a cage. At +4 the black oxide as a net of technetium and oxygen. At +1 a technetium with six equal ligands around it.")
def states(c):
    """P10, Chapter 10, fig:mkn-states. Schematic."""
    page(c, FULL, 3.0)
    xs = (1.75, 5.05, 8.35, 11.65)
    for x, y, n in zip(xs, (6.9, 6.4, 6.15, 5.4), ("7", "5", "4", "1"), strict=True):
        c.segment((x - 1.35, y), (x + 1.35, y), color=DAUGHTER, width=2.0)
        words(c, x, y + 0.38, "\\textbf{+" + n + "}", color=DAUGHTER)
    for a, b, p, q, n in ((0, 1, 6.9, 6.4, "2"), (1, 2, 6.4, 6.15, "1"), (2, 3, 6.15, 5.4, "3")):
        way(c, (xs[a] + 1.4, p), (xs[b] - 1.4, q), color=BETA, width=1.4)
        words(c, (xs[a] + xs[b]) / 2, max(p, q) + 0.35, "+" + n + " e$^-$", color=BETA)
    y = 3.2
    oxygens(c, xs[0], y, (45, 135, 225, 315))
    tc(c, xs[0], y)
    words(c, xs[0] + 0.95, y + 0.75, "$-$")
    for s in (-1, 1):
        for v in (-0.35, 0.05):
            c.segment((xs[1], y), (xs[1] + 0.7 * s, y + v - 0.12), color="#4B5563", width=1.6)
            c.circle((xs[1] + 0.75 * s, y + v - 0.12), 0.13, color=BETA, fill=tint(BETA, 0.6), width=0.8, layer=MARK)
        c.path([(xs[1] + 0.86 * s, y - 0.02), (xs[1] + 1.15 * s, y - 0.25), (xs[1] + 0.86 * s, y - 0.5)], smooth=True, color=BETA, width=1.6)
    c.path([(xs[1] - 0.7, y - 0.6), (xs[1], y - 1.05), (xs[1] + 0.7, y - 0.6)], smooth=True, color=BETA, width=1.6)
    for d in (-0.06, 0.06):
        c.segment((xs[1] + d, y), (xs[1] + d, y + 0.75), color="#4B5563", width=1.4)
    c.circle((xs[1], y + 0.85), 0.2, color="#8F2F2F", fill="#E8A5A5", width=0.9, layer=MARK)
    tc(c, xs[1], y)
    rect(c, xs[2] - 1.25, y - 0.95, xs[2] + 1.25, y + 0.95, color="#4B5563", fill="#DADDE2", width=0.8)
    for i in range(4):
        for j in range(3):
            tc(c, xs[2] - 0.93 + 0.62 * i, y - 0.62 + 0.62 * j, 0.17)
            if i < 3:
                c.circle((xs[2] - 0.62 + 0.62 * i, y - 0.62 + 0.62 * j), 0.12, color="#8F2F2F", fill="#E8A5A5", width=0.8, layer=MARK)
            if j < 2:
                c.circle((xs[2] - 0.93 + 0.62 * i, y - 0.31 + 0.62 * j), 0.12, color="#8F2F2F", fill="#E8A5A5", width=0.8, layer=MARK)
    for a in (90, 270, 20, 160, 200, 340):
        u, v = xs[3] + 0.8 * math.cos(math.radians(a)), y + 0.8 * math.sin(math.radians(a))
        c.segment((xs[3], y), (u, v), color="#4B5563", width=1.6)
        c.circle((u, v), 0.21, color=MOTHER, fill=tint(MOTHER, 0.55), width=0.9, layer=MARK)
    tc(c, xs[3], y)
    words(c, xs[3] + 1.2, y + 0.95, "+")
    for x, two in zip(xs, (("pertechnetate,", "TcO$_4^-$"), ("the core Tc=O", "in a cage"), ("the black oxide,", "TcO$_2$"), ("an ion with", "six ligands")), strict=True):
        lines(c, x, 1.3, two, pos="center")


@figure("p10-10-cage-and-address", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three columns: heart, bone, kidney. In each an orange dot for technetium-99m sits in another cage: an ion with six ligands for the heart, a cage with phosphorus groups for the bone, a cage with four arms for the kidney. An arrow goes to a simple drawing of the organ, and from each the same green gamma ray leaves.")
def cage(c):
    """P10, Chapter 10, fig:mkn-cage. Schematic."""
    page(c, FULL, 3.0)
    for x, organ, name in ((2.2, "heart", "six ligands, one charge"), (6.73, "bone", "groups with phosphorus"), (11.2, "kidney", "a cage with four arms")):
        words(c, x, 7.3, "\\textbf{" + organ + "}")
        y = 5.8
        if organ == "heart":
            for a in (90, 270, 25, 155, 205, 335):
                u, v = x + 0.68 * math.cos(math.radians(a)), y + 0.68 * math.sin(math.radians(a))
                c.segment((x, y), (u, v), color="#4B5563", width=1.4)
                c.circle((u, v), 0.18, color=MOTHER, fill=tint(MOTHER, 0.55), width=0.9, layer=MARK)
        elif organ == "bone":
            for s in (-1, 1):
                for v in (-0.45, 0.45):
                    c.segment((x, y), (x + 0.75 * s, y + v), color="#4B5563", width=1.4)
                    c.polygon([(x + 0.75 * s + 0.24 * math.cos(math.radians(a)), y + v + 0.24 * math.sin(math.radians(a))) for a in (90, 210, 330)], color="#A16207", fill=tint("#A16207", 0.55), width=1.0, layer=MARK)
                c.path([(x + 0.95 * s, y - 0.4), (x + 1.2 * s, y), (x + 0.95 * s, y + 0.4)], smooth=True, color="#A16207", width=1.4)
        else:
            for a in (45, 135, 225, 315):
                u, v = x + 0.68 * math.cos(math.radians(a)), y + 0.6 * math.sin(math.radians(a))
                c.segment((x, y), (u, v), color="#4B5563", width=1.4)
                c.circle((u, v), 0.14, color=BETA, fill=tint(BETA, 0.6), width=0.9, layer=MARK)
            c.path([(x + 0.45, y + 0.5), (x, y + 0.75), (x - 0.45, y + 0.5)], smooth=True, color=BETA, width=1.6)
            for s in (-1, 1):
                c.path([(x + 0.52 * s, y + 0.36), (x + 0.8 * s, y), (x + 0.52 * s, y - 0.36)], smooth=True, color=BETA, width=1.6)
        tc(c, x, y, 0.22)
        words(c, x, 4.65, name)
        way(c, (x, 4.3), (x, 3.5), color=INK, width=1.6)
        if organ == "heart":
            t = np.linspace(0, 2 * math.pi, 60)
            pts = [(x + 0.052 * 16 * math.sin(a) ** 3, 2.35 + 0.052 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in t]
            c.polygon(pts[:-1], color="#9F3A3A", fill="#EDB7B7", width=1.2)
        elif organ == "bone":
            for s in (-1, 1):
                for v in (-0.2, 0.2):
                    c.circle((x + 0.85 * s, 2.3 + v), 0.25, color="#8C7A58", fill="#EDE3CB", width=1.2, layer=FILL)
            rect(c, x - 0.85, 2.12, x + 0.85, 2.48, color="#EDE3CB", fill="#EDE3CB", width=0.2, layer=MARK)
            for v in (2.12, 2.48):
                c.segment((x - 0.66, v), (x + 0.66, v), color="#8C7A58", width=1.2)
        else:
            t = np.linspace(0, 2 * math.pi, 60)[:-1]
            pts = [(x + 0.55 * math.cos(a) - 0.33 * math.exp(-(((a - 2 * math.pi) if a > math.pi else a) ** 2) / 0.35) * 1.0, 2.3 + 0.85 * math.sin(a)) for a in t]
            c.polygon(pts, color="#7A3B3B", fill="#D9A3A0", width=1.2)
        c.circle((x - (0.15 if organ == "kidney" else 0), 2.3), 0.11, color=DAUGHTER, fill=DAUGHTER, width=0.6, layer=MARK)
        wave = np.linspace(0, 1, 70)
        c.path([(x + 1.28 + 0.9 * w, 2.3 + 0.35 * w + 0.09 * math.sin(2 * math.pi * 5 * w)) for w in wave], smooth=False, color=GAMMA, width=1.4)
        words(c, x + 1.6, 2.95, "$\\gamma$", color=GAMMA)
    words(c, 6.73, 0.7, "the same nucleus and the same gamma ray each time: 140.5 keV", color=GAMMA)


@figure("p10-10-why-140-is-good", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Pairs of bars for three energies of photons. At 140.5 keV, technetium-99m, 22 percent pass 10 cm of water and 6.8 percent pass 1 mm of lead. At 511 keV, a positron, it is 38 and 84 percent. At 662 keV, caesium-137, it is 42 and 88 percent.")
def good(c):
    """P10, Chapter 10, fig:mkn-140."""
    page(c, FULL, 3.1)
    f = Plot(c, (1.3, 1.6, 13.1, 6.5), (0, 3), (0, 100))
    f.axes(yticks=range(0, 101, 20), ylabel="share that passes, percent")
    for k, (kev, name, w, p) in enumerate(((140.5, "technetium-99m", "22", "6.8"), (511, "a positron", "38", "84"), (662, "caesium-137", "42", "88"))):
        for x, share, want, color in ((k + 0.22, passes(kev, water=10), w, WATER), (k + 0.54, passes(kev, lead=0.1), p, "#4B5563")):
            y = 100 * float(share)
            assert f"{y:.{1 if '.' in want else 0}f}" == want
            (u0, v0), (u1, v1) = f.at(x, 0), f.at(x + 0.26, y)
            rect(c, u0, v0, u1, v1, color=color, fill=tint(color, 0.45), width=1.2)
            f.text(x + 0.13, y + 5, want, color=color)
        u, v = f.at(k + 0.51, 0)
        words(c, u, v - 0.4, f"\\textbf{{{kev:g} keV}}", color=GAMMA)
        words(c, u, v - 0.85, name)
    for x, color, name in ((6.4, WATER, "10 cm of water"), (10.2, "#4B5563", "1 mm of lead")):
        rect(c, x, 7.2, x + 0.4, 7.5, color=color, fill=tint(color, 0.45))
        words(c, x + 0.55, 7.35, name, pos="right", color=color)


@figure("p10-10-check-which-property", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two columns with five boxes each and no lines between them. Left the properties: half-life six hours; gamma ray of 140 keV; a mother with 66 hours; many oxidation states; almost no beta rays. Right the needs: it can travel; it fits into many cages; it spares a dose that gives no picture; it lasts a morning's work and is over next day; it leaves the body and stops in the detector.")
def which(c):
    """P10, Chapter 10, fig:mkn-check-property. The lines are left to the reader."""
    page(c, FULL, 3.0)
    words(c, 2.4, 7.2, "what technetium-99m has", color=DAUGHTER)
    words(c, 10.1, 7.2, "what the hospital needs", color=MOTHER)
    left = (("half-life of six hours",), ("gamma ray of 140 keV",), ("a mother with 66 hours",), ("many oxidation states",), ("almost no beta rays",))
    right = (("can travel",), ("fits into many cages",), ("spares a dose that", "gives no picture"), ("lasts for the work of a morning", "and is over the next day"), ("leaves the body and", "stops in the detector"))
    for k in range(5):
        y = 6.2 - 1.3 * k
        card(c, 0.2, y - 0.5, 4.8, y + 0.5, color=DAUGHTER, fill="white", width=1.1)
        card(c, 7.3, y - 0.5, 13.1, y + 0.5, color=MOTHER, fill="white", width=1.1)
        words(c, 2.5, y, left[k][0])
        lines(c, 10.2, y + 0.22 * (len(right[k]) - 1), right[k], pos="center", step=0.44)
        for x in (5.15, 6.95):
            c.circle((x, y), 0.08, color=GREY, fill=GREY, width=0.5, layer=MARK)


@figure("p10-10-melting-ice-on-the-road", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The share that is left, in percent, against the days on the road. Molybdenum-99 falls slowly: 78 percent after one day, 47 after three, 28 after five. Technetium-99m falls to 6 percent after one day and is near zero after two.")
def ice(c):
    """P10, Chapter 10, fig:mkn-ice."""
    page(c, FULL, 3.0)
    f = Plot(c, (1.3, 1.3, 13.1, 6.8), (0, 5.2), (0, 105))
    f.axes(xticks=range(6), yticks=range(0, 101, 20), xlabel="time on the road, days", ylabel="left, percent of the start")
    f.curve(lambda t: 100 * 0.5 ** (24 * t / HALF_MO), 0, 5.2, color=MOTHER, width=2.4)
    f.curve(lambda t: 100 * 0.5 ** (24 * t / HALF_TC), 0, 5.2, color=DAUGHTER, width=2.4)
    for day, half, want, color, dy in ((1, HALF_MO, 78, MOTHER, 6), (3, HALF_MO, 47, MOTHER, 6), (5, HALF_MO, 28, MOTHER, 6), (1, HALF_TC, 6, DAUGHTER, 6)):
        y = 100 * 0.5 ** (24 * day / half)
        assert round(y) == want
        f.dots([day], [y], r=2.6, color=color)
        f.text(day + 0.05, y + dy, str(want), color=color, pos="right")
    f.text(1.6, 80, "the mother, molybdenum-99", color=MOTHER, pos="right")
    f.text(1.35, 14, "technetium-99m, sent by itself", color=DAUGHTER, pos="right")


@figure("p10-10-summary-hit-limit-milk", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="Four pictures. Two sums: nitrogen-14 and helium-4 with 9 protons and 9 neutrons on both sides. A rare hit: a wide field with a few dots and particles that miss. The limit: a curve that climbs and stays under a dashed line. The mother stays: a molybdate ion on a surface and a pertechnetate ion that leaves.")
def summary(c):
    """P10, Chapter 10, fig:mkn-summary."""
    page(c, FULL, 3.5)
    for x, y, name in ((0.1, 4.55, "two sums"), (6.85, 4.55, "a rare hit"), (0.1, 0.1, "the limit"), (6.85, 0.1, "the mother stays, the daughter leaves")):
        card(c, x, y, x + 6.5, y + 4.2, color="#9AA3AF", fill="white")
        words(c, x + 3.25, y + 3.8, "\\textbf{" + name + "}")
    y = 6.7
    heap(c, 1.0, y, 7, 7, 0.13)
    words(c, 1.75, y, "+")
    heap(c, 2.25, y, 2, 2, 0.13)
    way(c, (2.75, y), (3.65, y), width=1.6)
    heap(c, 4.45, y, 8, 9, 0.13)
    words(c, 5.3, y, "+")
    proton(c, 5.75, y, 0.13)
    words(c, 3.35, 5.45, "9 protons and 9 neutrons, before and after")
    rect(c, 7.4, 5.0, 12.8, 7.9, color="#B9C0CA", fill="#F1F3F6", width=0.9)
    dots = [(8.0 + 1.05 * i + (0.3 if j % 2 else 0), 5.45 + 1.0 * j) for j in range(3) for i in range(5)]
    for u, v in dots:
        c.circle((u, v), 0.05, color=INK, fill=INK, width=0.4, layer=MARK)
    for u, v in ((8.6, 5.9), (9.8, 6.0), (11.0, 7.0), (12.4, 5.9), (7.75, 7.0), (9.65, 7.15), (11.6, 5.2)):
        assert all(math.hypot(u - a, v - b) > 0.25 for a, b in dots)
        for s in (-1, 1):
            c.segment((u - 0.1, v - 0.1 * s), (u + 0.1, v + 0.1 * s), color="#A16207", width=1.5)
    f = Plot(c, (0.9, 0.9, 6.2, 3.3), (0, 6), (0, 1.15))
    f.axes(xlabel="time", ylabel="stock")
    f.level(1, color=GREY, width=1.2)
    f.curve(lambda t: 1 - 0.5**t, 0, 6, color=MOTHER, width=2.4)
    rect(c, 7.3, 1.1, 12.9, 3.4, color=tint(WATER, 0.82), fill=tint(WATER, 0.82), width=0.2)
    rect(c, 7.3, 0.55, 12.9, 1.1, color="#8C7A58", fill=tint("#B9A98C", 0.45), width=1.1)
    for k in range(8):
        words(c, 7.65 + 0.7 * k, 0.86, "+")
    for u in (8.1, 9.4):
        ion(c, u, 1.55, "Mo")
    ion(c, 11.0, 2.6, "Tc")
    way(c, (11.5, 2.6), (12.7, 2.6), color=WATER, width=1.6)
    c.path([(10.3, 1.4), (10.4, 1.95), (10.65, 2.3)], smooth=True, color=DAUGHTER, width=1.2, dash="dashed")


assert daughter(24) < mother(24) and L2 > L1 and SHARE < 1
