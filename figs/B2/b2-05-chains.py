"""B2, Chapter 5: the molecules of glycolysis as chains, the plan in three acts, the summary, and the sugars of the checks."""

from _b2 import books
from _b2_05 import (BPG, CARBON, DHAP, ELECTRON, F6P, FBP, FINE, FULL, G6P, GAP, GAP2, GLUCOSE, GREY, INK, NARROW, PEP, PG2, PG3, PHOSPHATE, PYRUVATE, RIGHT, WRONG,
                    atp, card, chain, cross, figure, formula, gate, hook, number, page, pee, phosphate, tint, tray, words)
from _b2_numbers import STEPS, step

ACT = ("#B45309", "#0F766E", "#4338CA")


def disc3(c, x, y, r=0.17):
    c.circle((x, y), r, fill=CARBON, color=CARBON, width=0.8)


@figure("b2-05-plan-in-three-acts", size=(FULL, 2.55), kind="drawing",
        alt="Three fields from left to right. Put on handles: a chain of six black discs gets a purple disc at each end, from two ATP. Cut: two chains of three with one "
            "purple disc each. Collect: each chain of three takes one more purple disc from the water, then four purple discs go to four ADP, and two loaded trays stand below.")
def acts(c):
    page(c, FULL, 2.55)
    edge = [(0.1, 4.5), (4.7, 7.9), (8.1, 13.36)]
    for (a, b), ink, name in zip(edge, ACT, ("one: put on handles", "two: cut", "three: collect"), strict=True):
        card(c, a, 0.1, b, 6.35, ink, tint(ink, 0.95))
        words(c, (a + b) / 2, 6.0, name, ink)
    for k in range(6):
        disc3(c, 1.05 + 0.5 * k, 4.75)
    c.arrow((2.3, 4.4), (2.3, 3.45), color=INK, width=1.1)
    for x in (1.0, 3.6):
        atp(c, x, 3.95, 0.3, "")
        words(c, x, 3.35, "ATP", size=FINE)
    for k in range(6):
        disc3(c, 1.05 + 0.5 * k, 2.2)
    for x in (0.55, 4.05):
        pee(c, x, 2.2)
    words(c, 2.3, 1.2, "two come from ATP", PHOSPHATE)
    for y, s in ((4.3, 1), (2.2, -1)):
        for k in range(3):
            disc3(c, 5.75 + 0.5 * k, y)
        pee(c, 5.25, y)
    c.segment((4.95, 3.25), (7.65, 3.25), color=WRONG, width=1.4, dash="dashed")
    words(c, 6.3, 1.2, "three and three")
    for y in (4.3, 2.2):
        pee(c, 8.6, y)
        for k in range(3):
            disc3(c, 9.1 + 0.5 * k, y)
        pee(c, 10.6, y)
        c.arrow((10.95, y), (11.65, y), color=INK, width=1.1)
        for j in (0, 1):
            atp(c, 12.1 + 0.85 * j, y, 0.3, "")
            words(c, 12.1 + 0.85 * j, y - 0.6, "ATP", size=FINE)
        c.arrow((10.6, y + 0.85), (10.6, y + 0.26), color=PHOSPHATE, width=1.1)
        words(c, 10.6, y + 1.05, "from the water", PHOSPHATE, size=FINE)
    for j in (0, 1):
        tray(c, 8.75 + 0.8 * j, 1.05, r=0.26, words="")
    words(c, 9.95, 1.05, "two loaded trays", pos="right")
    words(c, 9.95, 0.55, "all four go to ADP", PHOSPHATE, pos="right")


ROW1 = [("glucose", GLUCOSE), ("glucose|6-phosphate", G6P), ("fructose|6-phosphate", F6P), ("fructose|1,6-bisphosphate", FBP)]
ROW2 = [("glyceraldehyde|3-phosphate", GAP2), ("1,3-bisphospho-|glycerate", BPG), ("3-phospho-|glycerate", PG3), ("2-phospho-|glycerate", PG2),
        ("phosphoenol-|pyruvate", PEP), ("pyruvate", PYRUVATE)]


def name(c, x, y, said, **kw):
    for k, w in enumerate(said.split("|")):
        words(c, x, y - 0.38 * k, w, size=FINE, **kw)


def go(c, x0, x1, y, n, above=None):
    c.arrow((x0, y), (x1, y), color=INK, width=1.0)
    number(c, (x0 + x1) / 2, y + 0.34, n)


@figure("b2-05-ten-molecules", size=(FULL, 3.6), kind="structure",
        alt="Three rows of upright chains, to be read like lines of text, with the numbers of the steps on the arrows. First row: glucose, glucose 6-phosphate, fructose 6-phosphate and "
            "fructose 1,6-bisphosphate with the carbon numbers 1 to 6. Second row: the two pieces 1, 2, 3 and 4, 5, 6, then two chains with the double numbers 3 and 4, 2 and 5, 1 and 6. "
            "Third row: four more chains with double numbers, to pyruvate.")
def molecules(c):
    page(c, FULL, 3.6)
    lines = (8.85, ROW1, (None, 1, 2, 3)), (4.68, [("dihydroxyacetone|phosphate", DHAP), ("glyceraldehyde|3-phosphate", GAP), *ROW2[:2]], (4, None, 5, 6)), (2.2, ROW2[2:], (7, 8, 9, 10))
    for y, row, steps in lines:
        for k, ((said, rows), n) in enumerate(zip(row, steps, strict=True)):
            x = 1.8 + 3.33 * k
            chain(c, x, y, rows, 0.55)
            name(c, x + 0.1, y - 0.55 * len(rows) + 0.05, said)
            if n:
                go(c, x - 1.75, x - 1.15, y - (1.4 if len(rows) == 6 else 0.8), n)
    words(c, 1.8 + 3.33 / 2, 4.13, "and")


def cutline(c, x0, x1, y):
    c.segment((x0, y), (x1, y), color=WRONG, width=1.6, dash="dashed")


@figure("b2-05-why-move-it", size=(NARROW, 2.0), kind="structure",
        alt="Two chains of six carbon atoms with a dashed line. Left, the C=O is on carbon 1 and the line lies between carbon 2 and carbon 3: two and four. Right, the C=O is on "
            "carbon 2 and the line lies between carbon 3 and carbon 4: three and three.")
def why(c):
    page(c, NARROW, 2.0)
    y, s = 4.7, 0.62
    for x, rows, at, up, low in ((2.4, G6P, 2, "two", "four"), (8.6, F6P, 3, "three", "three")):
        where = next(k for k, r in enumerate(rows) if r[2] == "=O")
        assert where + 2 == at
        chain(c, x, y, rows, s)
        cutline(c, x - 1.1, x + 1.5, y - (at - 0.5) * s)
        words(c, x + 1.75, y - (at - 1) / 2 * s, up + " carbon atoms", RIGHT if up == low else WRONG, pos="right")
        words(c, x + 1.75, y - (at + 2.5) * s + (0.0 if at == 3 else 0.35), low + " carbon atoms", RIGHT if up == low else WRONG, pos="right")
    words(c, 2.4, 0.55, "C=O on carbon 1")
    words(c, 8.6, 0.55, "C=O on carbon 2")


@figure("b2-05-check-handles", size=(NARROW, 1.7), kind="structure",
        alt="Two chains of five carbon atoms with an arrow between them. Before, the C=O is on carbon 1. After, the C=O is on carbon 2 and carbon 1 carries an OH.")
def check_handles(c):
    page(c, NARROW, 1.7)
    tail = [("3", "H", "OH", 1), ("4", "H", "OH", 1), ("5", "H2", "OH", 0)]
    one, two = [("1", "H", "=O", 1), ("2", "H", "OH", 1), *tail], [("1", "H2", "OH", 1), ("2", "", "=O", 1), *tail]
    assert formula(one) == formula(two) == (5, 10, 5, 0, 0)
    chain(c, 3.2, 3.85, one)
    chain(c, 9.0, 3.85, two)
    c.arrow((5.2, 2.6), (6.9, 2.6), color=INK, width=1.1)
    words(c, 3.2, 0.5, "before")
    words(c, 9.0, 0.5, "after")
    words(c, 12.5, 4.0, "invented", GREY, pos="left", size=FINE)


@figure("b2-05-check-the-cut", size=(NARROW, 2.05), kind="structure",
        alt="A chain of seven carbon atoms with the numbers 1 to 7. The C=O is on carbon 2. Carbon 1 and carbons 3 to 7 carry an OH.")
def check_cut(c):
    page(c, NARROW, 2.05)
    rows = [("1", "H2", "OH", 1), ("2", "", "=O", 1), *[(str(k), "H", "OH", 1) for k in (3, 4, 5, 6)], ("7", "H2", "OH", 0)]
    assert formula(rows) == (7, 14, 7, 0, 0)
    chain(c, 3.4, 4.7, rows)
    words(c, 5.6, 3.6, "Between which two carbon", pos="right")
    words(c, 5.6, 3.1, "atoms does it open?", pos="right")
    words(c, 5.6, 2.2, "What stands at the new ends?", pos="right")
    words(c, 12.5, 0.5, "invented", GREY, pos="left", size=FINE)


@figure("b2-05-two-trioses-one-door", size=(FULL, 1.75), kind="structure",
        alt="Four chains of three. The ketone with carbon 3 at the top, 2 and 1 with its phosphate; a double arrow with the number 5 to the aldehyde with the same numbers; beside it the "
            "aldehyde 4, 5, 6 of the lower half; after an equals sign one chain with the double numbers 3 and 4, 2 and 5, 1 and 6.")
def one_door(c):
    page(c, FULL, 1.75)
    turned = [("3", "H2", "OH", 1), ("2", "", "=O", 1), ("1", "H2", "OP", 0)]
    up = [("3", "H", "=O", 1), ("2", "H", "OH", 1), ("1", "H2", "OP", 0)]
    assert formula(turned) == formula(up) == formula(GAP)
    y, s = 3.55, 0.75
    chain(c, 1.0, y, turned, s)
    name(c, 1.5, 1.1, "ketone,|upper half, turned")
    c.arrow((2.75, y - s + 0.07), (3.95, y - s + 0.07), color=INK, width=1.0)
    c.arrow((3.95, y - s - 0.09), (2.75, y - s - 0.09), color=INK, width=1.0)
    number(c, 3.35, y - s + 0.45, 5)
    chain(c, 4.85, y, up, s)
    name(c, 5.2, 1.1, "aldehyde|from it")
    words(c, 7.1, y - s, "and")
    chain(c, 8.3, y, GAP, s)
    name(c, 8.6, 1.1, "aldehyde,|lower half")
    words(c, 10.35, y - s, "=")
    chain(c, 11.75, y, GAP2, s)
    name(c, 12.0, 1.1, "one and the|same molecule")


def pill(c, x, y, said, w=1.1, h=0.36, ink=GREY):
    k = said.count("|")
    c.rounded_rect(x - w, y - h, x + w, y + h, 0.12, fill="white", color=ink, width=0.9)
    for j, s in enumerate(said.split("|")):
        words(c, x, y + 0.17 * k - 0.34 * j, s, size=FINE)


@figure("b2-05-problem-other-sugars", size=(FULL, 3.0), kind="drawing",
        alt="A plan of boxes with arrows. Glucose, glucose 6-phosphate, fructose 6-phosphate and fructose 1,6-bisphosphate stand in the middle row, with an ATP at the first and the third arrow; the "
            "last box is cut into dihydroxyacetone phosphate and glyceraldehyde 3-phosphate. From above glycogen comes in with a free phosphate over glucose 1-phosphate. From below fructose "
            "comes in with an ATP and is cut into dihydroxyacetone phosphate and glyceraldehyde, which takes an ATP, and glycerol with an ATP and an empty tray.")
def other(c):
    page(c, FULL, 3.0)
    w, a, b, d, e = 1.12, 6.95, 5.45, 2.75, 0.75

    def go2(x0, x1, y, pay=None):
        c.arrow((x0, y), (x1, y), color=INK, width=1.1)
        if pay:
            pay(c, (x0 + x1) / 2 - 0.05, y + 0.38, 0.26, "")

    pill(c, 1.25, a, "glycogen")
    pill(c, 4.75, a, "glucose|1-phosphate", w)
    go2(2.42, 3.58, a)
    phosphate(c, 3.0, a + 0.3, words="")
    words(c, 6.1, a, "a free phosphate, no ATP", GREY, pos="right", size=FINE)
    c.arrow((4.75, a - 0.4), (4.75, b + 0.42), color=INK, width=1.1)
    for x, said, pay in ((1.25, "glucose", atp), (4.75, "glucose|6-phosphate", None), (8.25, "fructose|6-phosphate", atp), (11.95, "fructose 1,6-|bisphosphate", None)):
        pill(c, x, b, said, w)
        if said.startswith("glucose|") or pay:
            go2(x + w + 0.05, (x + 3.5 if x < 8 else 11.95) - w - 0.05, b, pay)
    for x, n in ((2.95, 1), (6.5, 2), (10.1, 3)):
        number(c, x, b - 0.32, n, r=0.17)
    fork = 4.25
    c.segment((11.95, b - 0.38), (11.95, fork), color=INK, width=1.1)
    c.arrow((11.95, fork), (11.95, d + 0.42), color=INK, width=1.1)
    c.path([(11.95, fork), (8.25, fork), (8.25, d + 0.42)], color=INK, width=1.1, arrow="->")
    number(c, 11.95, 4.65, 4, r=0.17)
    pill(c, 8.25, d, "dihydroxyacetone|phosphate", 1.3)
    pill(c, 11.95, d, "glyceraldehyde|3-phosphate", 1.2)
    c.arrow((9.62, d), (10.68, d), color=INK, width=1.1)
    number(c, 10.1, d + 0.3, 5, r=0.17)
    pill(c, 1.25, d, "glycerol")
    pill(c, 4.75, d, "glycerol|3-phosphate", w)
    go2(2.42, 3.58, d, atp)
    go2(5.92, 6.88, d)
    tray(c, 6.35, d + 0.42, full=False, r=0.24, words="")
    pill(c, 1.25, e, "fructose|(in the liver)", w)
    pill(c, 4.75, e, "fructose|1-phosphate", w)
    pill(c, 8.25, e, "glyceraldehyde", 1.3)
    go2(2.42, 3.58, e, atp)
    go2(5.92, 6.88, e)
    c.path([(6.25, e), (6.25, 1.65), (8.25, 1.65), (8.25, d - 0.42)], color=INK, width=1.1, arrow="->")
    c.path([(9.62, e), (11.95, e), (11.95, d - 0.42)], color=INK, width=1.1, arrow="->")
    atp(c, 10.7, e + 0.38, 0.26, "")


def coin(c, x, y, said, ink, r=0.17):
    c.circle((x, y), r, fill=ink, color=ink, width=0.8)
    c.text((x, y), rf"\textbf{{{said}}}", color="white", gap=0, size=FINE)


def play():
    """The game of the lab, step by step: P discs on the cards, ATP won or lost, e discs on the trays, water."""
    on, gain, e, water, rows = 0, 0, 0, 0, {}
    for n in range(1, 11):
        if n in (1, 3):
            on, gain = on + 1, gain - 1
        if n == 6:
            on, e = on + 2, e + 4
        if n in (7, 10):
            on, gain = on - 2, gain + 2
        if n == 9:
            water += 2
        rows[n] = (on, gain, e, water)
    return rows


@figure("b2-05-lab-carbon-cards", size=(FULL, 2.75), kind="drawing",
        alt="Left a table with six cards in a column, numbered 1 to 6, a slip with C=O beside card 1, a sheet ATP with two P discs, two free P discs, a sheet ADP, two empty trays and four e "
            "discs. Right an empty page with rows for the steps 1 and 2, 3 to 5, 6, 7 and 8, 9 and 10, and four columns.")
def cards(c):
    page(c, FULL, 2.75)
    card(c, 0.1, 0.15, 5.85, 6.8, "#A8A29E", "#F5F1EA")
    for k in range(6):
        y = 6.2 - 1.0 * k
        c.rounded_rect(1.0, y - 0.42, 1.65, y + 0.42, 0.06, fill="white", color=CARBON, width=1.0)
        words(c, 1.325, y, str(k + 1))
    c.polygon([(1.85, 5.95), (2.75, 5.95), (2.75, 6.45), (1.85, 6.45)], fill="white", color=INK, width=0.8)
    words(c, 2.3, 6.2, "C=O", size=FINE)

    def sheet(x0, y0, x1, y1, said):
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color=GREY, width=0.8)
        words(c, (x0 + x1) / 2, y1 - 0.25, said, size=FINE)

    sheet(3.3, 4.95, 5.5, 6.0, "ATP")
    sheet(3.3, 3.6, 5.5, 4.65, "ADP")
    for k in (0, 1):
        coin(c, 4.1 + 0.6 * k, 5.3, "P", PHOSPHATE)
        coin(c, 2.3, 4.5 - 0.6 * k, "P", PHOSPHATE)
        sheet(2.4 + 1.65 * k, 1.75, 3.85 + 1.65 * k, 3.0, r"$\mathrm{NAD^+}$")
    words(c, 2.3, 3.4, "free", GREY, size=FINE)
    for k in range(4):
        coin(c, 3.05 + 0.5 * k, 0.85, "e", "#1D4ED8")
    x, y, wide, tall = 6.25, 6.15, (1.75, 1.3, 1.5, 1.35, 1.15), 0.86
    for k, (said, inside) in enumerate(zip(("after step", "P discs|on cards", "ATP won|or lost", "e discs|on trays", "water"), wide, strict=True)):
        u = x + sum(wide[:k])
        for j, s in enumerate(said.split("|")):
            words(c, u + inside / 2, y + (0.17 if "|" in said else 0) - 0.34 * j, s, GREY, size=FINE)
        if k:
            c.segment((u, 0.45), (u, 6.55), color=GREY, width=0.6)
    for k, said in enumerate(("1 and 2", "3, 4 and 5", "6", "7 and 8", "9", "10")):
        v = y - 0.45 - tall * (k + 0.5)
        words(c, x + 0.85, v, said)
        c.segment((x, v + tall / 2), (x + sum(wide), v + tall / 2), color=GREY, width=0.6)
    c.segment((x, 0.54), (x + sum(wide), 0.54), color=GREY, width=0.6)
    assert [play()[n] for n in (2, 5, 6, 8, 9, 10)] == [(1, -1, 0, 0), (2, -2, 0, 0), (4, -2, 4, 0), (2, 0, 4, 0), (2, 0, 4, 2), (0, 2, 4, 2)]


@figure("b2-05-error-four-atp", size=(FULL, 2.0), kind="drawing",
        alt="Two pages. Left, with a cross: only the last act, four triangles of ATP, and the words plus four. Right, with a hook: the first act with two ATP that are paid, the last act with four "
            "that are made, and the words minus two plus four is plus two.")
def error_four(c):
    page(c, FULL, 2.0)
    for x0, x1, ink in ((0.1, 5.3, WRONG), (5.8, 13.36, RIGHT)):
        card(c, x0, 0.1, x1, 4.95, ink)
    cross(c, 0.65, 4.45)
    hook(c, 6.35, 4.45)
    words(c, 2.7, 4.35, "steps 6 to 10", GREY)
    words(c, 7.9, 4.35, "steps 1 to 5", GREY)
    words(c, 11.4, 4.35, "steps 6 to 10", GREY)
    c.segment((9.45, 1.5), (9.45, 4.6), color=GREY, width=0.7, dash="dashed")
    for k in range(4):
        for x in (1.95, 10.65):
            atp(c, x + 1.5 * (k % 2), 3.45 - 1.15 * (k // 2), 0.3, "")
    for k in range(2):
        atp(c, 7.15 + 1.5 * k, 2.9, 0.3, "")
    words(c, 7.9, 2.0, "paid", PHOSPHATE)
    words(c, 11.4, 1.55, "made", PHOSPHATE)
    words(c, 2.7, 1.55, "made", PHOSPHATE)
    words(c, 2.7, 0.65, r"$+4$", WRONG)
    words(c, 9.6, 0.65, r"$-2 + 4 = +2$", RIGHT)


@figure("b2-05-summary-ten-steps", size=(FULL, 3.35), kind="drawing",
        alt="Three fields with the ten steps. Handles: steps 1 to 3, with a gate at 1 and at 3 and two ATP paid. Cut: steps 4 and 5. Collect: steps 6 to 10, each twice, with a gate at 10, two loaded "
            "trays and four ATP. Below, a table of the four books: carbon 6 and 3 plus 3; electrons 24, and 20 plus 4 on trays; phosphate 2 from ATP and 2 from the water, and 4 on ADP; protons "
            "none, and 2 in the water; Gibbs energy minus 74.0 standard and about minus 98 in the red cell, in kJ/mol.")
def summary(c):
    page(c, FULL, 3.35)
    std, cell = sum(k * g for *_, g, k in STEPS), sum(step(n) * STEPS[n - 1][3] for n in range(1, 11))
    assert abs(std + 74.0) < 0.05 and abs(cell + 98.0) < 0.5, (std, cell)
    top, low = 8.4, 4.5
    for (a, b), ink, said in zip(((0.1, 4.35), (4.5, 7.2), (7.35, 13.36)), ACT, ("put on handles", "cut", "collect, twice"), strict=True):
        card(c, a, low, b, top, ink, tint(ink, 0.95))
        words(c, (a + b) / 2, top - 0.35, said, ink)
    y = 6.9
    xs = {1: 0.95, 2: 2.25, 3: 3.5, 4: 5.2, 5: 6.5, 6: 8.1, 7: 9.3, 8: 10.4, 9: 11.5, 10: 12.6}
    c.segment((0.35, y), (13.1, y), color=GREY, width=1.0)
    for n, x in xs.items():
        ink = ACT[0] if n < 4 else ACT[1] if n < 6 else ACT[2]
        if n in (1, 3, 10):
            gate(c, x + 0.42, y, 0.6)
        number(c, x, y, n, ink, r=0.23)
    for x in (xs[1], xs[3]):
        atp(c, x, 5.75, 0.28, "")
        words(c, x, 5.1, "paid", PHOSPHATE, size=FINE)
    words(c, 5.85, 5.75, "3 + 3", CARBON)
    for s in (-0.3, 0.3):
        tray(c, xs[6] + 0.1 + s, 5.75, r=0.25, words="")
        atp(c, xs[7] + 0.25 + s, 5.7, 0.26, "")
        atp(c, xs[10] - 0.1 + s, 5.7, 0.26, "")
    words(c, xs[6] + 0.1, 5.1, "NADH", ELECTRON, size=FINE)
    words(c, xs[7] + 0.25, 5.1, "ATP", PHOSPHATE, size=FINE)
    words(c, xs[10] - 0.1, 5.1, "ATP", PHOSPHATE, size=FINE)
    books(c, 0.2, 4.2, 13.0, {"carbon": ("6", "3 + 3"), "electrons": ("24", "20, and 4 on two trays"), "phosphate": ("2 from ATP, 2 from the water", "4 on ADP"),
                              "protons": ("", "2 in the water"), "Gibbs energy": ("", r"$-74.0$ standard, about $-98$ in the cell")}, first=2.6, line=0.62)
