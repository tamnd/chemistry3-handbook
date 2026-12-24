"""I1, Chapter 11, Section 11.7, the summary and the problems. The six leads, the forecast for astatine, one page with the column, three charts."""

from _i1_11 import AFFINITY, ATOMS, BLUE, FULL, GAP, GOLD, HUE, INK, MARK, PITTSBURGH, RED, UNDER, VAPOUR, X, YEARS, box, bulb, card, frame, label, lines, math, np, page, text, tint

from chb.figlib import figure

LEAD = (("Li", 207.4, 185.1), ("Na", 162.5, 140.2), ("K", 130.5, 108.2), ("Cs", 110.5, 88.2), ("Ag", 77.5, 55.2), ("H", 178.8, 156.5))
assert all(abs(a - b - 22.3) < 0.06 for _, a, b in LEAD)


@figure("i1-11-lab-leads", size=(5.03, 2.75), kind="graph",
        alt="Six bars: the lead of the fluoride over the chloride in kJ/mol. Lithium 207.4, sodium 162.5, potassium 130.5, caesium 110.5, silver 77.5, hydrogen 178.8. The first part of each bar is the same, 22.3. "
            "The rest is the last step.")
def leads(c):
    page(c, 5.03, 2.75)
    x0, k = 1.4, 0.046
    for v in (0, 50, 100, 150, 200):
        c.segment((x0 + k * v, 0.95), (x0 + k * v, 6.0), color="muted", width=0.4 if v else 0.9, dash="dotted" if v else "solid", layer=UNDER)
        label(c, x0 + k * v, 0.62, str(v), "ink", "center")
    for i, (m, lead, last) in enumerate(LEAD):
        y = 5.55 - 0.82 * i
        a, b = x0 + k * 22.3, x0 + k * lead
        box(c, x0, y - 0.25, a, y + 0.25, INK, "#334155", 0.8)
        box(c, a, y - 0.25, b, y + 0.25, BLUE, tint(BLUE, 0.65), 0.8)
        text(c, x0 - 0.25, y, m, pos="left")
        label(c, (a + b) / 2, y, f"{last:.1f}", BLUE, "center")
        label(c, b + 0.15, y, f"{lead:.1f}", "ink")
    label(c, x0 + k * 11, 6.4, "22.3", INK, "center")
    label(c, x0 + k * 95, 6.4, "last step", BLUE, "center")
    label(c, 12.5, 0.2, "lead of the fluoride, kJ/mol", "ink", "left")


@figure("i1-11-data-colours", size=(FULL, 3.0), kind="graph",
        alt="Two graphs of the gaps 4.36, 3.76, 2.99 and 2.36 eV. Left over the period 2 to 5, with a line that reaches 1.68 eV at period 6. Right over the energy to take an electron from the atom, 17.42, 12.97, 11.81 "
            "and 10.45 eV. A line through the last three reaches 1.70 eV at 9.32, one through the last two reaches 1.84 eV. A shaded band goes from 1.6 to 1.9 eV.")
def two_ways(c):
    page(c, FULL, 3.0)
    gaps = [GAP[x] for x in X]
    price = [float(ATOMS[x]["ionization_eV"]) for x in X]
    f = frame(c, (2, 6.4), (1, 5), (0.95, 1.05, 5.9, 6.5))
    g = frame(c, (9, 18), (1, 5), (7.75, 1.05, 12.9, 6.5))
    f.axes("", "", xticks=[2, 3, 4, 5, 6], yticks=[1, 2, 3, 4, 5])
    g.axes("", "", xticks=[10, 12, 14, 16, 18], yticks=[1, 2, 3, 4, 5])
    for h, a, b in ((f, 2, 6.4), (g, 9, 18)):
        c.polygon([h(a, 1.6), h(b, 1.6), h(b, 1.9), h(a, 1.9)], color=None, fill=tint(GOLD, 0.72), layer=UNDER)
    m, n = np.polyfit((2, 3, 4, 5), gaps, 1)
    assert round(6 * m + n, 2) == 1.68
    c.segment(f(2, 2 * m + n), f(6.2, 6.2 * m + n), color="muted", width=1.0, dash="dashed")
    p, q = np.polyfit(price[1:], gaps[1:], 1)
    assert round(9.31751 * p + q, 2) == 1.70
    c.segment(g(9.1, 9.1 * p + q), g(14.2, 14.2 * p + q), color="muted", width=1.0, dash="dashed")
    s = (gaps[2] - gaps[3]) / (price[2] - price[3])
    assert round(gaps[3] + s * (9.31751 - price[3]), 2) == 1.84
    c.segment(g(9.1, gaps[3] + s * (9.1 - price[3])), g(12.6, gaps[3] + s * (12.6 - price[3])), color=MARK, width=0.9, dash="dotted")
    for i, x in enumerate(X):
        for r, dx, dy in ((f(2 + i, gaps[i]), 0.12, 0.3), (g(price[i], gaps[i]), 0.17 if x != "F" else -0.1, -0.24 if x != "F" else 0.32)):
            c.circle(tuple(r), 0.11, color=HUE[x], fill=HUE[x])
            text(c, r[0] + dx, r[1] + dy, x, HUE[x], "right")
    for r in (f(6, 1.75), g(9.32, 1.75)):
        c.segment((r[0], r[1] - 0.2), (r[0], r[1] + 0.2), color=GOLD, width=2.2)
        label(c, r[0] + 0.08, r[1] - 0.42, "At ?", GOLD, "right" if r[0] > 7 else "center")
    label(c, 0.1, 7.2, "gap in eV", "muted")
    label(c, 6.9, 7.2, "gap in eV", "muted")
    label(c, 6.2, 0.25, "period", "ink", "left")
    label(c, 13.3, 0.25, "to take an electron from the atom, eV", "ink", "left")


@figure("i1-11-summary-halogens", size=(FULL, 3.0), kind="story",
        alt="The column of the halogens. For each a bulb and four numbers. Step by step: distance of the centres 141, 199, 228, 267 pm, and gap 4.36, 3.76, 2.99, 2.36 eV. With a jump at fluorine: electron affinity 328, "
            "349, 325, 295, and energy of the bond 158, 243, 193, 151 kJ/mol.")
def summary(c):
    page(c, FULL, 3.0)
    cols = ((4.3, ("distance of", "the centres, pm"), ("141", "199", "228", "267")), (6.75, ("gap,", "eV"), tuple(f"{GAP[x]:.2f}" for x in X)),
            (9.65, ("electron", "affinity, kJ/mol"), tuple(str(AFFINITY[x]) for x in X)), (12.1, ("energy of the", "bond, kJ/mol"), ("158", "243", "193", "151")))
    card(c, 2.95, 0.15, 7.95, 7.5, MARK, tint(MARK, 0.95))
    card(c, 8.25, 0.15, 13.4, 7.5, RED, tint(RED, 0.96))
    label(c, 5.45, 7.15, "step by step", MARK, "center")
    label(c, 10.8, 7.15, "a jump at fluorine", RED, "center")
    for i, x in enumerate(X):
        y = 4.95 - 1.35 * i
        bulb(c, 0.75, y, 0.48, VAPOUR[x], neck=0.16, line=0.8)
        text(c, 1.75, y, x, HUE[x])
        for u, _, v in cols:
            odd = i == 0 and u > 8
            text(c, u, y, rf"\textbf{{{v[i]}}}" if odd else v[i], RED if odd else "ink")
        if i:
            c.segment((3.15, y + 0.67), (7.75, y + 0.67), color="muted", width=0.35)
            c.segment((8.45, y + 0.67), (13.2, y + 0.67), color="muted", width=0.35)
    for u, words, _ in cols:
        lines(c, u, 6.5, *words, pos="center", color="muted")


@figure("i1-11-problem-cut-axis", size=(4.24, 2.35), kind="graph",
        alt="A chart with two bars and an axis that begins at 323 kJ/mol. Chlorine 349 and fluorine 328. The bar of chlorine looks about five times as high.")
def cut_axis(c):
    page(c, 4.24, 2.35)
    f = frame(c, (0, 2), (323, 352), (1.5, 0.9, 7.9, 5.0))
    assert round((349 - 323) / (328 - 323), 1) == 5.2
    c.arrow(f(0, 323), (1.5, 5.4), width=0.8)
    c.segment(f(0, 323), f(2, 323), width=0.8)
    for v in (325, 330, 335, 340, 345, 350):
        c.segment(f(0, v), f(2, v), color="muted", width=0.4, dash="dotted", layer=UNDER)
        label(c, 1.35, f(0, v)[1], str(v), "ink", "left")
    for i, (name, v, col) in enumerate((("chlorine", 349, HUE["Cl"]), ("fluorine", 328, HUE["F"]))):
        (u, y0), y1 = f(i + 0.5, 323), f(0, v)[1]
        box(c, u - 0.8, y0, u + 0.8, y1, col, tint(col, 0.4), 1.0)
        text(c, u, 0.5, name)
    label(c, 0.1, 5.65, "kJ/mol", "muted")


@figure("i1-11-problem-label-of-salt", size=(3.71, 2.1), kind="drawing",
        alt="An invented label of a packet of salt. Contents: salt, potassium iodate. Iodine: 25 mg in 1 kg, 0.0025 percent.")
def salt_label(c):
    page(c, 3.71, 2.1)
    card(c, 0.4, 0.25, 9.0, 5.1, BLUE, "#F5F9FE", r=0.2, width=1.3)
    text(c, 4.7, 4.55, r"\textbf{SEA SALT WITH IODINE}", BLUE)
    c.segment((0.8, 4.1), (8.6, 4.1), color=BLUE, width=0.7)
    for i, (a, b) in enumerate((("Contents", "salt, potassium iodate"), ("Iodine", "25 mg in 1 kg"), ("", r"0.0025 \%"), ("Weight", "500 g"))):
        y = 3.55 - 0.68 * i
        label(c, 0.9, y, a, "muted")
        label(c, 3.2, y, b, "ink")
    label(c, 8.6, 0.6, "invented", "muted", "left")


@figure("i1-11-problem-two-ways", size=(FULL, 2.7), kind="graph",
        alt="The deaths from typhoid in Pittsburgh from 1900 to 1931 twice. Left on an even axis from 0 to 120: a cliff after 1907. Right on an axis where each step is a factor of ten, from 1 to 100: a line that goes down "
            "all the way to 1931.")
def problem_two_ways(c):
    page(c, FULL, 2.7)
    v, years = PITTSBURGH, list(YEARS)
    f = frame(c, (1900, 1931), (0, 120), (0.95, 0.95, 6.1, 5.9))
    f.axes("", "", xticks=[1900, 1910, 1920, 1930], yticks=[0, 20, 40, 60, 80, 100, 120])
    g = frame(c, (1900, 1931), (0, 2.1), (7.75, 0.95, 12.9, 5.9))
    g.axes("", "", xticks=[1900, 1910, 1920, 1930], yticks=[0, 1, 2], yticklabels=["1", "10", "100"])
    f.curve((years, list(v)), color=RED, width=1.6)
    g.curve((years, [math.log10(w) for w in v]), color=RED, width=1.6)
    for t, w in zip(years, v, strict=True):
        c.circle(tuple(f(t, w)), 0.055, color=RED, fill=RED)
        c.circle(tuple(g(t, math.log10(w))), 0.055, color=RED, fill=RED)
    label(c, 0.05, 6.55, "deaths for each 100,000 people", "muted")
    label(c, 6.85, 6.55, "the same, by factors of ten", "muted")
    label(c, 13.3, 0.22, "year", "ink", "left")
