"""I1, Chapter 13: the map of the data lab, the drawings of three problems, and the picture of the summary."""

import math

from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el

from _i1_13 import DOWN, HEAT, MARK, MERCURY, NUMBER, STICK, UP, box, fish, page, rect, say, step, words

COLOURS = "real"   # dark mode of the site keeps them

GOLD = "#E6B422"                                            # the colour of the metal
CHLORIDES = (("Si", "SiCl2(g)", "SiCl4(liq)", 521), ("Sn", "SnCl2(cr)", "SnCl4(liq)", 186), ("Pb", "PbCl2(cr)", "PbCl4(liq)", -30))
OXIDES = (("Si", "SiO(g)", "SiO2(cr quartz)", 811), ("Ge", "GeO(cr brown)", "GeO2(cr hexagonal)", 339), ("Sn", "SnO(cr)", "SnO2(cr)", 295),
          ("Pb", "PbO(cr red)", "PbO2(cr)", 58))


@figure("i1-13-data-inert-pair", size=(FULL, 3.5), kind="graph",
        alt="A map with the heat of the lower compound from 0 to minus 400 to the right and the heat of the higher one from 0 to minus 1000 up, in kJ/mol. A thin line joins the places where both are equal. "
            "Blue squares for four oxides stand above it, by 811 for silicon, 339 for germanium, 295 for tin and 58 for lead. Brown circles for the chlorides stand above it by 521 for silicon and "
            "186 for tin, and below it by 30 for lead.")
def the_map(c):
    page(c, FULL, 3.5)
    x0, y0, x1, y1 = 1.5, 1.05, 12.9, 8.0

    def at(a, b):
        return x0 + (x1 - x0) * -a / 400, y0 + (y1 - y0) * -b / 1000

    for a in range(0, -401, -100):
        c.segment(at(a, 0), at(a, -1000), color="light", width=0.6)
        c.label(at(a, 0), str(a).replace("-", "{-}"), pos="below", gap=4, size="footnotesize")
    for b in range(0, -1001, -200):
        c.segment(at(0, b), at(-400, b), color="light", width=0.6)
        c.label(at(0, b), str(b).replace("-", "{-}"), pos="left", gap=4, size="footnotesize")
    c.segment(at(0, 0), at(-400, 0), width=1.0)
    c.segment(at(0, 0), at(0, -1000), width=1.0)
    c.segment(at(0, 0), at(-400, -400), width=1.4, color=MARK)
    words(c, 0.1, 8.5, "higher compound, kJ/mol", "right")
    words(c, x1, 0.12, "lower compound, kJ/mol", "left")
    for rows, colour, square in ((OXIDES, UP, True), (CHLORIDES, DOWN, False)):
        for s, low, high, printed in rows:
            a, b = HEAT[low], HEAT[high]
            p, foot = at(a, b), at(a, a)
            c.segment(foot, p, color=colour, width=1.0, dash="dashed")
            if square:
                rect(c, p[0] - 0.13, p[1] - 0.13, p[0] + 0.13, p[1] + 0.13, fill=colour, width=0.7)
            else:
                c.circle(p, 0.15, fill=colour, width=0.7)
            star = r"^{*}" if "(g)" in low else ""
            c.label(p, rf"\mathrm{{{s}}}{star}", pos="above" if s != "Pb" else "right" if square else "below", gap=6 if s != "Pb" or not square else 8, size="footnotesize")
            y = foot[1] - 0.2 if s == "Pb" and square else p[1] - 0.12 if s == "Pb" else (foot[1] + p[1]) / 2 + (0.5 if s == "Ge" else 0)
            c.label((p[0], y), say(a - b, printed).replace("-", "{-}"), pos="right", gap=6 if s != "Pb" else 8, size="footnotesize", color=colour)
    rect(c, 9.6, 7.45, 9.86, 7.71, fill=UP, width=0.7)
    words(c, 10.1, 7.58, "oxides", "right")
    c.circle((9.73, 6.98), 0.15, fill=DOWN, width=0.7)
    words(c, 10.1, 6.98, "chlorides", "right")
    words(c, 5.3, 1.45, "equal", "right", color=MARK)


# ------------------------------------------------------------------------------------------------------------- problems
@figure("i1-13-problem-cycle-of-thallium", size=(0.85 * FULL, 2.6), kind="energy-profile",
        alt="Three levels. The first is TlCl and Cl2. A blue arrow goes up from it to TlCl and two chlorine atoms, 243.4. A brown arrow goes down to TlCl3, with an empty box beside it. "
            "A third arrow shows that TlCl3 lies 110.9 below the first level.")
def cycle(c):
    page(c, 0.85 * FULL, 2.6)
    k, zero = 0.0118, 2.35
    up, down = NUMBER["Cl-Cl"], NUMBER["TlCl takes 2 Cl"]
    top, low = zero + k * up, zero + k * (up - down)
    assert abs(top - zero - k * 243.4) < 0.01
    c.segment((0.3, zero), (11.1, zero), color="muted", width=0.7, dash="dashed")
    for x0, x1, y in ((0.3, 3.2, zero), (3.9, 7.0, top), (7.7, 10.9, low)):
        rect(c, x0, y - 0.045, x1, y + 0.045, fill="ink")
    c.label((1.75, zero), r"\mathrm{TlCl + Cl_2}", pos="below", gap=6)
    c.label((5.45, top), r"\mathrm{TlCl + 2\,Cl}", pos="above", gap=5)
    c.label((9.3, low), r"\mathrm{TlCl_3}", pos="below", gap=6)
    step(c, 4.4, zero, top, say(up, 243.4, 1), "right", 2.6)
    step(c, 8.2, top, low, "", "right", 2.6)
    c.segment((7.0, top), (8.4, top), color="muted", width=0.7, dash="dashed")
    rect(c, 8.5, 3.35, 10.0, 4.15, fill="white", color=DOWN, width=1.4)
    c.arrow((10.4, zero), (10.4, low + 0.05), width=1.2, both=True)
    c.label((10.5, (zero + low) / 2), say(down - up, 110.9, 1), pos="right", gap=3, size="footnotesize")
    words(c, 0.1, 6.2, "heat, kJ for one mole", "right")


@figure("i1-13-problem-fish-label", size=(0.8 * FULL, 2.5), kind="drawing",
        alt="A flat round tin with a label. On the label stand a fish, the words tuna in water, albacore, drained weight 150 grams, and ingredients: fish, water, salt.")
def label(c):
    page(c, 0.8 * FULL, 2.5)
    m, a, b = 5.4, 5.1, 0.75

    def rim(y, start, end):
        return [(m + a * math.cos(math.radians(t)), y + b * math.sin(math.radians(t))) for t in range(start, end + 1, 5)]

    c.polygon([*rim(1.0, 180, 360), *reversed(rim(5.1, 180, 360))], fill="#C9CED6", width=1.0)
    c.polygon([*rim(1.45, 180, 360), *reversed(rim(4.65, 180, 360))], fill="#FDF6E3", width=0.8)
    c.polygon(rim(5.1, 0, 355), fill="#DDE1E7", width=1.0)
    c.polygon([(m + 0.93 * (x - m), 5.1 + 0.88 * (y - 5.1)) for x, y in rim(5.1, 0, 355)], fill="#EEF1F4", color="muted", width=0.7)
    fish(c, 2.75, 2.75, 0.95, fill="#9DB4C8")
    c.text((6.7, 3.42), "Tuna in water", pos="center", gap=0, size="large", color=UP)
    words(c, 6.7, 2.83, "albacore")
    words(c, 6.7, 2.3, "drained weight 150 g")
    words(c, 6.7, 1.77, "fish, water, salt", color="muted")


@figure("i1-13-problem-two-shapes", size=(0.85 * FULL, 1.8), kind="structure",
        alt="Two molecules, A and B. In each a grey metal atom M stands between two green chlorine atoms. In A the three atoms lie on a straight line. In B the molecule is bent, with the chlorine atoms at the lower left and the lower right.")
def shapes(c):
    page(c, 0.85 * FULL, 1.8)
    for m, name, y, angle in ((2.8, "A", 2.3, 0), (8.65, "B", 3.0, 41)):
        ends = [(m + d * 1.75 * math.cos(math.radians(angle)), y - 1.75 * math.sin(math.radians(angle))) for d in (-1, 1)]
        for p in ends:
            c.segment((m, y), p, color=STICK, width=4)
        for p in ends:
            el.atom(c, p, "Cl", r=0.52)
        c.circle((m, y), 0.66, fill="#C3C9D1", width=1.0)
        c.label((m, y), r"\mathrm{M}", pos="center", gap=0)
        words(c, m - 2.5, 4.15, name, color=MARK)


# -------------------------------------------------------------------------------------------------------------- summary
@figure("i1-13-summary-heavy", size=(FULL, 2.9), kind="drawing",
        alt="Four fields. Lead keeps its pair: two bonds pay 213 and 243 kJ/mol are needed; the bonds are weak and the pair is dear. Mercury flows: it melts 105 kelvin lower, for its 6s pair is held close. "
            "Gold is yellow: it takes light from 1.9 in place of 3.5 electronvolts, for 6s lies lower and 5d higher. The car battery has 2.13 in place of 0.39 volts, for lead(IV) lies high.")
def summary(c):
    page(c, FULL, 2.9)
    w = 3.2
    fields = (("lead keeps its pair", ("two bonds pay 213,", "243 are needed"), ("weak bonds,", "a dear pair")),
              ("mercury flows", ("melts 105 K lower", ""), ("its 6s pair", "is held close")),
              ("gold is yellow", ("takes light from", "1.9 eV, not 3.5"), ("6s lies lower,", "5d lies higher")),
              ("a battery starts cars", ("2.13 V in one cell,", "not 0.39"), ("lead at +4", "lies high")))
    for i, (name, number, why) in enumerate(fields):
        x = 0.04 + i * (w + 0.2)
        m = x + w / 2
        box(c, x, 0.05, x + w, 7.25)
        words(c, m, 6.85, name)
        for j, row in enumerate(number):
            words(c, m, 2.95 - 0.45 * j, row, color=MARK)
        c.segment((x + 0.35, 1.95), (x + w - 0.35, 1.95), color="muted", width=0.6)
        for j, row in enumerate(why):
            words(c, m, 1.4 - 0.5 * j, row)
        if i == 0:
            for d, h, colour in ((-0.55, 243, MARK), (0.55, 213, DOWN)):
                rect(c, m + d - 0.33, 3.55, m + d + 0.33, 3.55 + 0.0095 * h, fill=colour)
        elif i == 1:
            c.polygon([(m + 1.05 * math.cos(math.radians(t)), 4.75 + (0.78 if t < 180 else 0.62) * math.sin(math.radians(t))) for t in range(0, 360, 6)], fill=MERCURY, width=1.0)
            c.polygon([(m - 0.45 + 0.3 * math.cos(math.radians(t)), 5.08 + 0.13 * math.sin(math.radians(t))) for t in range(0, 360, 10)], fill="white", color=None)
        elif i == 2:
            c.circle((m, 4.8), 1.0, fill=GOLD, width=1.0)
            c.circle((m, 4.8), 0.7, fill="#F4F6F8", width=1.0)
        else:
            rect(c, m - 1.05, 3.75, m + 1.05, 5.4, fill="#3B4654")
            rect(c, m - 1.05, 5.05, m + 1.05, 5.4, fill=tint(MARK, 0.4))
            for d in (-0.65, 0.65):
                rect(c, m + d - 0.16, 5.4, m + d + 0.16, 5.7, fill="#C9CED6")
            c.text((m - 0.65, 4.65), "−", pos="center", gap=0, color="white")
            c.text((m + 0.65, 4.65), "+", pos="center", gap=0, color="white")
