"""I1, Chapter 3, Section 2: the line of Latimer, the steps that it leaves out and the weights of a skipped step."""

from _i1_03 import DOWN, FINE, GOLD, MAPS, MARK, PULL, WRONG, card, lines, near, page, signed, slope, tex, tint

from chb.figlib import FULL, figure

CL = [(7, "ClO4-"), (5, "ClO3-"), (3, "HClO2"), (1, "HClO"), (0, "Cl2"), (-1, "Cl-")]
assert [(z, s) for z, s, _ in reversed(MAPS["Cl", "acid"])] == CL
VOLTS = {(7, 5): 1.226, (5, 3): 1.157, (3, 1): 1.673, (1, 0): 1.630, (0, -1): 1.360}


def line(c, x0, y, species, volts, step, size="", numbers=True, gap=0.62, color=PULL):
    """One line of Latimer from x0 to the right: species (number, formula) and the potentials between them."""
    for i, (z, s) in enumerate(species):
        x = x0 + i * step
        c.label((x, y), tex(s), pos="center", size=size)
        if numbers:
            c.label((x, y + 0.42), signed(z), pos="above", gap=0, size=FINE, color="muted")
        if i:
            a, b = x - step + gap, x - gap
            c.arrow((a, y), (b, y), width=1.3, color=color)
            c.label(((a + b) / 2 - 0.03, y), volts[i - 1], pos="above", gap=3, size=FINE, color=color)


@figure("i1-03-latimer-line-read", size=(FULL, 2.15), kind="drawing",
        alt="The line of chlorine at pH 0: perchlorate, 1.226, chlorate, 1.157, chlorous acid, 1.673, hypochlorous acid, 1.630, "
            "chlorine, 1.360, chloride. Oxidation numbers +7 to -1 stand over the species. Notes point to one arrow: the "
            "number is the reduction potential in volts, the arrow points to the species with more electrons, the pH stands "
            "in front.")
def latimer_line_read(c):
    page(c, FULL, 2.15)
    y = 2.75
    volts = [near(slope("Cl", "acid", a, b), v) for (a, b), v in VOLTS.items()]
    card(c, 0.05, y - 0.32, 1.2, y + 0.32, fill=tint(PULL, 0.85), color=PULL)
    c.text((0.62, y), "pH 0", size=FINE)
    line(c, 1.95, y, CL, volts, 2.18, gap=0.66)
    a = 1.95 + 3.5 * 2.18
    c.path([(a, y + 0.55), (a, 4.35)], width=0.7, color="muted")
    c.text((a + 0.1, 4.7), "the potential of this step, in volts", size=FINE, pos="center")
    c.path([(a + 0.4, y - 0.12), (a + 0.4, 1.75)], width=0.7, color="muted")
    c.text((a + 0.4, 1.45), "the arrow points to the species with more electrons", size=FINE, pos="center")
    c.text((1.95, 4.7), "oxidation number", size=FINE, pos="center")
    c.path([(1.95, 4.45), (1.95, y + 0.95)], width=0.7, color="muted")
    c.arrow((1.6, 0.55), (12.9, 0.55), width=2.0, color=DOWN)
    c.text((7.2, 0.55), "electrons come to chlorine", size=FINE, pos="below", gap=3, color=DOWN)


@figure("i1-03-fifteen-equations-in-one-line", size=(0.95 * FULL, 2.75), kind="drawing",
        alt="A triangle of fifteen fields, one for each pair of six species of chlorine in acid. Five dark fields on the edge "
            "hold the numbers of the line: 1.226, 1.157, 1.673, 1.630 and 1.360 volts. Ten pale fields hold the computed ones, "
            "from 1.388 to 1.584.")
def fifteen(c):
    page(c, 0.95 * FULL, 2.75)
    w, h, x0, top = 1.95, 0.84, 1.75, 5.75
    for j, (_, s) in enumerate(CL[1:]):
        c.label((x0 + (j + 0.5) * w, top + 0.4), tex(s), pos="center", size=FINE)
    n = 0
    for i, (z, s) in enumerate(CL[:-1]):
        y = top - (i + 1) * h
        c.label((x0 - 0.15, y + h / 2), tex(s), pos="left", gap=0, size=FINE)
        for j in range(i, 5):
            low = CL[j + 1][0]
            e = slope("Cl", "acid", z, low)
            on = j == i
            x = x0 + j * w
            c.rounded_rect(x + 0.05, y + 0.05, x + w - 0.05, y + h - 0.05, 0.08, fill=PULL if on else tint(PULL, 0.86),
                           color=PULL if on else "muted", width=0.6)
            c.label((x + w / 2, y + h / 2), near(e, VOLTS[z, low]) if on else f"{e:.3f}", pos="center", size=FINE,
                    color="white" if on else "ink")
            n += 1
    assert n == 15
    c.text((0.1, top + 0.4), "from", size=FINE, pos="right", gap=0)
    c.text((x0 - 0.05, top + 0.4), "to", size=FINE, pos="left", gap=0)
    c.path([(x0, top + 0.1), (0.05, top + 0.1)], width=0.6, color="muted")
    c.rounded_rect(1.8, 1.0, 2.25, 1.35, 0.06, fill=PULL, color=PULL, width=0.6)
    c.text((2.4, 1.18), "on the line", size=FINE, pos="right", gap=0)
    c.rounded_rect(1.8, 0.35, 2.25, 0.7, 0.06, fill=tint(PULL, 0.86), color="muted", width=0.6)
    c.text((2.4, 0.53), "computed from it, in volts", size=FINE, pos="right", gap=0)


@figure("i1-03-weights-not-sums", size=(FULL, 2.4), kind="drawing",
        alt="A beam with a scale from 1.0 to 1.8 volts. Two weights hang at 1.157 V, two at 1.673 V and one at 1.630 V. The "
            "beam rests on a wedge at 1.458 V and is level. A dashed mark at 1.487 shows the plain mean.")
def weights_not_sums(c):
    page(c, FULL, 2.4)
    steps = ((1.157, 2, r"\mathrm{ClO_3^-}\rightarrow\mathrm{HClO_2}"), (1.673, 2, r"\mathrm{HClO_2}\rightarrow\mathrm{HClO}"),
             (1.630, 1, r"\mathrm{HClO}\rightarrow\mathrm{Cl_2}"))
    mean = sum(e * n for e, n, _ in steps) / 5
    assert abs(mean - slope("Cl", "acid", 5, 0)) < 6e-4 and round(mean, 3) == 1.458

    def x(e):
        return 1.0 + (e - 1.1) / 0.65 * 11.4

    y = 2.5
    c.polygon([(0.6, y - 0.1), (12.9, y - 0.1), (12.9, y + 0.1), (0.6, y + 0.1)], fill=tint(GOLD, 0.45), width=1.0)
    for k in range(7):
        e = 1.1 + 0.1 * k
        c.segment((x(e), y - 0.1), (x(e), y - 0.28), width=0.9)
        c.label((x(e), y - 0.28), f"{e:.1f}", pos="below", gap=2, size=FINE)
    c.text((0.55, y - 0.95), "volts", size=FINE, pos="right", gap=0, color="muted")
    c.polygon([(x(mean), y - 0.1), (x(mean) - 0.55, 0.55), (x(mean) + 0.55, 0.55)], fill=tint(MARK, 0.35), color=MARK, width=1.4)
    c.label((x(mean) + 0.7, 0.9), r"1.458\,\mathrm{V}", pos="right", color=MARK)
    for e, n, s in steps:
        near(slope("Cl", "acid", *{1.157: (5, 3), 1.673: (3, 1), 1.630: (1, 0)}[e]), e)
        for i in range(n):
            c.rounded_rect(x(e) - 0.33, y + 0.13 + 0.62 * i, x(e) + 0.33, y + 0.71 + 0.62 * i, 0.08, fill=tint(PULL, 0.75), color=PULL, width=1.2)
            c.label((x(e), y + 0.42 + 0.62 * i), r"e^-", pos="center", size=FINE)
    c.label((x(1.157) - 0.45, 4.35), steps[0][2], pos="right", gap=0, size=FINE)
    c.label((x(1.157) - 0.45, 4.85), "1.157", pos="right", gap=0, size=FINE, color=PULL)
    c.label((x(1.673) + 0.9, 4.35), steps[1][2], pos="left", gap=0, size=FINE)
    c.label((x(1.673) + 0.9, 4.85), "1.673", pos="left", gap=0, size=FINE, color=PULL)
    c.label((x(1.630) - 1.0, 3.35), steps[2][2], pos="left", gap=0, size=FINE)
    c.label((x(1.630) - 1.0, 3.85), "1.630", pos="left", gap=0, size=FINE, color=PULL)
    c.path([(x(1.630) - 0.95, 3.3), (x(1.630) - 0.36, 2.95)], width=0.6, color="muted")


@figure("i1-03-misconception-volts-add", size=(0.95 * FULL, 2.45), kind="drawing",
        alt="Two cards for the step from iron(III) to iron. Left, crossed out: 0.769 minus 0.409 is 0.360 volts. Right, with a "
            "tick: one electron times 0.769 and two electrons times minus 0.409 are minus 0.049, divided by three electrons "
            "minus 0.016 volts.")
def volts_add(c):
    w = 0.95 * FULL
    page(c, w, 2.45)
    a, b, d = slope("Fe", "acid", 3, 2), slope("Fe", "acid", 2, 0), slope("Fe", "acid", 3, 0)
    near(a, 0.769), near(b, -0.409), near(d, -0.016)
    m = w * 2.54 / 2
    card(c, 0.1, 0.15, m - 0.35, 6.05, color=WRONG, width=1.4)
    card(c, m + 0.05, 0.15, 2 * m - 0.1, 6.05, color=MARK, width=1.4)
    c.text((m / 2 - 0.1, 5.6), "volts added", color=WRONG)
    c.text((1.5 * m, 5.6), "energies added", color=MARK)
    for i, (s, v, n) in enumerate(((r"\mathrm{Fe^{3+}}\rightarrow\mathrm{Fe^{2+}}", "0.769", 1),
                                   (r"\mathrm{Fe^{2+}}\rightarrow\mathrm{Fe}", "-0.409", 2))):
        y = 4.6 - 0.95 * i
        c.label((0.4, y), s, pos="right", gap=0, size=FINE)
        c.label((m - 0.7, y), v, pos="left", gap=0)
        for k in range(n):
            c.circle((m + 0.55 + 0.52 * k, y), 0.23, fill=tint(PULL, 0.75), color=PULL, width=1.0)
            c.label((m + 0.55 + 0.52 * k, y), r"e^-", pos="center", size="scriptsize")
        c.label((m + 1.45, y), rf"{n} \times ({v}) = {near(n * (a if i == 0 else b), 0.769 if i == 0 else -0.818)}", pos="right", gap=0, size=FINE)
    c.segment((0.35, 2.95), (m - 0.6, 2.95), width=0.9)
    c.segment((m + 0.3, 2.95), (2 * m - 0.35, 2.95), width=0.9)
    c.label((m - 0.7, 2.4), r"0.360\,\mathrm{V}", pos="left", gap=0, color=WRONG)
    c.label((m + 1.45, 2.4), r"\text{sum} = -0.049", pos="right", gap=0, size=FINE)
    c.label((m + 1.45, 1.5), r"-0.049/3 = -0.016\,\mathrm{V}", pos="right", gap=0, color=MARK)
    c.segment((m - 2.6, 2.05), (m - 0.6, 2.75), width=1.8, color=WRONG)
    lines(c, 0.4, 1.2, ("The two steps do not have", "the same electrons."), 0.48)
    lines(c, m + 0.35, 0.65, ("Three electrons share the sum.",))


@figure("i1-03-three-elements-three-lines", size=(FULL, 2.3), kind="drawing",
        alt="Three lines at pH 0 under one row of oxidation numbers. Chlorine: 1.226, 1.157, 1.673, 1.630, 1.360. Bromine: "
            "1.744, 1.491 for four electrons, 1.604, 1.077. Iodine: 1.589, 1.154 for four electrons, 1.431, 0.534.")
def three_lines(c):
    page(c, FULL, 2.3)
    xs = {7: 0.85, 5: 3.35, 3: 5.85, 1: 8.35, 0: 10.55, -1: 12.75}
    for z, x in xs.items():
        c.label((x, 5.45), signed(z), pos="center", size=FINE, color="muted")
    rows = (("Cl", (1.226, 1.157, 1.673, 1.630, 1.360), PULL), ("Br", (1.744, 1.491, 1.604, 1.077), "#9A3412"),
            ("I", (1.589, 1.154, 1.431, 0.534), "#6B21A8"))
    for i, (e, printed, colour) in enumerate(rows):
        y = 4.3 - 1.65 * i
        pts = list(reversed(MAPS[e, "acid"]))
        c.rounded_rect(0.05, y - 0.52, 13.4, y + 0.82, 0.12, fill=tint(colour, 0.93), color="none", width=0)
        for (z, s, _), (z2, _, _), v in zip(pts, pts[1:], printed, strict=False):
            a, b = xs[z] + 0.72, xs[z2] - 0.72
            c.arrow((a, y), (b, y), width=1.3, color=colour)
            c.label(((a + b) / 2, y), near(slope(e, "acid", z, z2), v), pos="above", gap=3, size=FINE, color=colour)
        for z, s, _ in pts:
            c.label((xs[z], y), tex(s), pos="center")


@figure("i1-03-check-false-mean", size=(0.9 * FULL, 2.0), kind="drawing",
        alt="A page of a notebook. Permanganate, an arrow with 1.700 V and three electrons, manganese dioxide, an arrow with "
            "1.230 V and two electrons, the ion Mn 2+. Below in handwriting: 1.700 plus 1.230 divided by 2 is 1.465 V.")
def false_mean(c):
    w = 0.9 * FULL * 2.54
    page(c, 0.9 * FULL, 2.0)
    near(slope("Mn", "acid", 7, 4), 1.700), near(slope("Mn", "acid", 4, 2), 1.230, slack=1e-3)   # as the printed heights give it
    c.polygon([(0.2, 0.15), (w - 0.2, 0.15), (w - 0.2, 4.95), (0.2, 4.95)], fill="#FBFBF4", width=0.9)
    for k in range(5):
        c.segment((0.2, 0.85 + 0.8 * k), (w - 0.2, 0.85 + 0.8 * k), color="#C9D8E8", width=0.6)
    c.segment((1.15, 0.15), (1.15, 4.95), color="#E3A5A5", width=0.8)
    y = 3.4
    for x, z, s in ((2.1, 7, "MnO4-"), (6.2, 4, "MnO2"), (10.4, 2, "Mn^2+")):
        c.label((x, y), tex(s), pos="center")
        c.label((x, y + 0.42), signed(z), pos="above", gap=0, size=FINE, color="muted")
    for a, b, v, n in ((2.95, 5.4, "1.700", 3), (7.0, 9.5, "1.230", 2)):
        c.arrow((a, y), (b, y), width=1.3, color=PULL)
        c.label(((a + b) / 2, y), v + r"\,\mathrm{V}", pos="above", gap=3, size=FINE, color=PULL)
        c.label(((a + b) / 2, y), rf"{n}\,e^-", pos="below", gap=4, size=FINE)
    c.label((1.6, 1.35), r"E^\circ = \frac{1.700 + 1.230}{2} = 1.465\,\mathrm{V}", pos="right", gap=0, color="#1F3A8A")
