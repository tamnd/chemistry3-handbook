"""B1, Chapter 14, Section 3 and the wrong idea about the bond: ATP with its parts and charges, the account of its bonds, what it pays, and how much of it."""

import math

from _b1 import DNA, PROTEIN, WRONG, cross, page, tint
from _b1_12 import base, group, heading, hung, line, sugar
from _b1_14 import ATP, GREY, HOT, WARM, Frame, bar, coin, pays, rows, say
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

COLOURS = "real"
PO, OH, MEASURED = 366, 463, -20.5                         # kJ/mol: two mean prices, and the measured heat of ATP and water
assert PO + OH == 829
RUST = "#92400E"


@figure("b1-14-atp-in-parts", size=(FULL, 3.0), kind="structure",
        alt="ATP in three tinted fields. Left: three phosphorus atoms in a row with oxygen atoms between them. The last one has two oxygen atoms with a minus sign, the two others have one each. "
            "Middle: the ring of the sugar ribose with two OH groups. Right: the base adenine with its two rings and an NH2 group.")
def atp(c):
    page(c, FULL, 3.0)
    for x0, x1, ink, name in ((0.1, 6.95, RUST, "three phosphate groups"), (7.05, 9.85, GREY, "sugar"), (9.95, 13.36, DNA, "base")):
        c.rounded_rect(x0, 1.05, x1, 6.75, 0.15, color=None, fill=tint(ink, 0.93), layer=FILL)
        heading(c, (x0 + x1) / 2, 7.05, name, ink)
    s = sugar(c, 8.55, 3.15, 1.0, three="OH", two="OH", colour=GREY, hot=False)
    y = s["C5"][1] + 0.35
    ps = [(5.75, y), (3.55, y), (1.35, y)]
    o = (6.75, y)
    line(c, s["C5"], o, 0, 0.17)
    line(c, o, ps[0], 0.17, 0.17)
    group(c, o, "O")
    for k, p in enumerate(ps):
        for d, letters, charge in (((0, 0.95), "O", ""), ((0, -0.95), "O", "-"), *((((-0.85, 0), "O", "-"),) if k == 2 else ())):
            q = (p[0] + d[0], p[1] + d[1])
            if d[1] > 0:
                for e in (-0.05, 0.05):
                    line(c, (p[0] + e, p[1]), (q[0] + e, q[1]), 0.18, 0.18)
            else:
                line(c, p, q, 0.18, 0.18)
            group(c, q, letters, charge=charge)
            if charge:
                c.circle((q[0] + 0.06, q[1] + 0.02), 0.36, color=HOT, width=0.9)
        group(c, p, "P")
        if k < 2:
            m = (p[0] - 1.1, p[1])
            line(c, p, m, 0.18, 0.17)
            line(c, m, ps[k + 1], 0.17, 0.18)
            group(c, m, "O")
    say(c, 3.5, 1.75, "four minus charges, close together", HOT)
    base(c, "A", hung("A", s["C1"], 40, 0.58), fill=tint(DNA, 0.82), sugar=True)
    say(c, 11.6, 1.75, "adenine", DNA)
    say(c, 8.45, 1.35, "ribose", GREY)
    say(c, 0.1, 0.55, "at pH 7.4", "mutedtext", "right")


@figure("b1-14-break-and-make", size=(FULL, 3.05), kind="graph",
        alt="Five bars one after the other in kilojoules per mole. The bond P-O breaks, plus 366. The bond O-H breaks, plus 463, and the account stands at 829. A new bond O-H forms, minus 463. "
            "A new bond P-O forms, minus 366, and the account stands at zero. The measured rest is minus 20.5, a thin bar under the line.")
def account(c):
    page(c, FULL, 3.05)
    at = Frame(c, (1.6, 1.6, 13.2, 6.9), (0, 5), (-100, 900), (), range(0, 801, 200), "", "kJ/mol")
    zero = at(0, 0)[1]
    c.segment((1.6, zero), (13.2, zero), color="ink", width=1.0)
    level = 0
    for k, (name, v) in enumerate(((["P-O", "breaks"], PO), (["O-H", "breaks"], OH), (["O-H", "forms"], -OH), (["P-O", "forms"], -PO), (["what is", "measured"], MEASURED))):
        a, b = at(k + 0.18, level), at(k + 0.82, level + v)
        colour = HOT if v > 0 else PROTEIN
        bar(c, a[0], a[1], b[0] - a[0], b[1] - a[1], colour, tint(colour, 0.6) if k < 4 else colour)
        x = (a[0] + b[0]) / 2
        say(c, x, (a[1] + b[1]) / 2 if k < 4 else zero + 0.35, ("$+$" if v > 0 else "$-$") + f"{abs(v):g}", "ink")
        rows(c, x, 0.85, name)
        level += v
        if k < 4:
            q = at(k + 1.18, level)
            c.segment((b[0], b[1]), (q[0], q[1]), color="muted", width=0.7, dash="dashed")
        if k == 3:
            assert level == 0


@figure("b1-14-standard-and-real", size=(FULL, 3.0), kind="graph",
        alt="What ATP pays in kilojoules per mole against the ratio of ATP to ADP, from 1 to 1000 in steps of ten. A straight line goes from 40.6 over 46.5 and 52.5 to 58.4. A dot at the ratio 17 "
            "stands at 48, for a bacterium. A dashed level line at 30.5 is the standard value.")
def ratio(c):
    page(c, FULL, 3.0)
    at = Frame(c, (1.3, 1.45, 10.2, 6.7), (0, 3), (25, 65), (), range(30, 61, 10), "ATP for one ADP", "what ATP pays, kJ/mol")
    for k, t in enumerate(("1", "10", "100", "1000")):
        q = at(k, 25)
        c.segment(q, q - (0, 0.09), color="ink", width=0.7)
        say(c, q[0], q[1] - 0.3, t)
    c.path([at(0, -pays(1)), at(3, -pays(1000))], color=PROTEIN, width=2.2)
    c.segment(at(0, -ATP), at(3, -ATP), color=GREY, width=1.4, dash="dashed")
    say(c, 10.3, at(3, -ATP)[1], "standard: 30.5", GREY, "right")
    r = 9.6 / 0.55
    p = at(math.log10(r), -pays(r))
    c.point(p, color=HOT, r=3.2)
    say(c, p[0] - 0.1, p[1] + 0.42, "a bacterium: 48", HOT, "left")
    a, b, e = at(1.7, -pays(10 ** 1.7)), at(2.7, -pays(10 ** 1.7)), at(2.7, -pays(10 ** 2.7))
    c.path([a, b, e], color="ink", width=0.9)
    say(c, (a[0] + b[0]) / 2, a[1] - 0.28, "ten times the ratio")
    say(c, e[0] + 0.12, (b[1] + e[1]) / 2, "5.9 more", "ink", "right")
    assert round(WARM * math.log(10), 1) == 5.9
    rows(c, 10.4, 3.7, ["phosphate:", "20 mmol/L", "37 °C"], "mutedtext", "right")


@figure("b1-14-kilograms-a-day", size=(FULL, 2.9), kind="drawing",
        alt="Two cubes of one material drawn to the same scale. The small one is the stock of ATP, 51 grams. The large one, nearly nine times as high, is what is made in one day, 34 kilograms. "
            "Between them a loop from ATP to ADP and back, with the words: each one about 670 times.")
def kilograms(c):
    page(c, FULL, 2.9)
    moles = 0.40 * 8400 / 50
    day, stock = moles * 507 / 1000, 0.1 * 507
    assert round(day, 1) == 34.1 and round(stock, 1) == 50.7 and round(moles / 0.1) == 672

    def cube(x, y, a):
        s = 0.3 * a
        c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill="#FDE68A", color=RUST, width=1.1)
        c.polygon([(x, y + a), (x + s, y + a + s), (x + a + s, y + a + s), (x + a, y + a)], fill="#FEF3C7", color=RUST, width=1.1)
        c.polygon([(x + a, y), (x + a + s, y + s), (x + a + s, y + a + s), (x + a, y + a)], fill="#FCD34D", color=RUST, width=1.1)

    big = 4.2
    small = big * (stock / 1000 / day) ** (1 / 3)
    assert 8.7 < big / small < 8.8
    cube(1.3, 1.6, small)
    rows(c, 1.55, 0.85, ["in the body at", "one moment: 51 g"])
    cube(7.6, 1.6, big)
    rows(c, 9.9, 0.85, ["made in one day:", "34 kg"])
    x, y, r = 4.6, 3.9, 1.05
    for a, b in ((160, 25), (-20, -155)):
        pts = [(x + r * math.cos(math.radians(a + (b - a) * i / 30)), y + r * math.sin(math.radians(a + (b - a) * i / 30))) for i in range(31)]
        c.path(pts[:-1], color=DNA, width=1.8)
        c.arrow(pts[-3], pts[-1], color=DNA, width=1.8)
    say(c, x - r - 0.05, y, "ADP")
    say(c, x + r + 0.05, y, "ATP")
    rows(c, x, y + 1.75, ["each one goes round", "about 670 times"])


@figure("b1-14-check-where-energy", size=(0.95 * FULL, 2.2), kind="story",
        alt="Four boxes with a sentence each. A: The bond is full of energy, and it comes out when the bond breaks. B: The charges push the last group off, and that is all of it. "
            "C: The products with their water lie lower, and the cell stands far from its balance. D: Heat comes out and pushes the neighbour uphill.")
def who(c):
    w = 0.95 * FULL
    page(c, w, 2.2)
    text = {"A": ["The bond is full of energy.", "It breaks, and then", "the energy comes out."], "B": ["The charges push", "the last group off,", "and that is all of it."],
            "C": ["The products with their water", "lie lower, and the cell stands", "far from its balance."], "D": ["Heat comes out,", "and it pushes", "the neighbour uphill."]}
    for k, (n, t) in enumerate(text.items()):
        x, y = 0.15 + 6.35 * (k % 2), 2.9 - 2.7 * (k // 2)
        c.rounded_rect(x, y, x + 6.1, y + 2.45, 0.25, color=GREY, width=1.0, fill="#F8FAFC")
        c.circle((x + 0.6, y + 1.7), 0.34, fill=tint(DNA, 0.85), color=DNA, width=1.2)
        heading(c, x + 0.6, y + 1.7, n, DNA)
        rows(c, x + 1.15, y + 1.2, t, pos="right", step=0.5)


@figure("b1-14-error-energy-in-the-bond", size=(FULL, 2.85), kind="graph",
        alt="Left, crossed out: ATP with a star at the bond before its last phosphate, and arrows that go out. Right: two bars in kilojoules per mole. The first goes up by 829, for the bonds that "
            "break. The second goes down by 850, for the new bonds and the water, and ends 20.5 under the start.")
def error(c):
    page(c, FULL, 2.85)
    c.segment((5.6, 0.4), (5.6, 6.9), color="light", width=0.8)
    coin(c, 0.8, 3.7, 2)
    x, y = 2.75, 3.7
    star = [(x + (0.62 if k % 2 == 0 else 0.3) * math.cos(math.radians(22.5 * k)), y + (0.62 if k % 2 == 0 else 0.3) * math.sin(math.radians(22.5 * k))) for k in range(16)]
    c.polygon(star, fill="#FCA5A5", color=WRONG, width=1.1)
    coin(c, 3.72, 3.7, 1, base=False)
    for a in (65, 115, -65, -115):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.arrow((x + 0.75 * u, y + 0.75 * v), (x + 1.5 * u, y + 1.5 * v), color=WRONG, width=1.6)
    say(c, x, 5.7, "energy comes out", WRONG)
    cross(c, x, 1.35, 0.42, width=3.0)
    at = Frame(c, (7.0, 0.95, 13.1, 6.4), (0, 2.6), (-120, 900), (), range(0, 801, 200), "", "kJ/mol")
    zero = at(0, 0)[1]
    c.segment((7.0, zero), (13.1, zero), color="ink", width=1.0)
    total = PO + OH
    a, b = at(0.2, 0), at(0.95, total)
    bar(c, a[0], a[1], b[0] - a[0], b[1] - a[1], HOT, tint(HOT, 0.6))
    rows(c, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, ["bonds", "break", "$+$829"])
    a, b = at(1.35, total), at(2.1, MEASURED)
    bar(c, a[0], a[1], b[0] - a[0], b[1] - a[1], PROTEIN, tint(PROTEIN, 0.6))
    assert round(total - MEASURED, 1) == 849.5
    rows(c, (a[0] + b[0]) / 2, (at(0, total)[1] + zero) / 2, ["new bonds,", "and water", "$-$850"])
    c.segment(at(0.95, total), at(1.35, total), color="muted", width=0.7, dash="dashed")
    say(c, b[0] + 0.12, b[1] - 0.12, "$-$20.5", PROTEIN, "right")


