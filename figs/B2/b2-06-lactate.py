"""B2, Chapter 6: one step to lactate, the charges on both sides, and where the acid of a muscle comes from."""

from _b2_06 import (
    COO,
    FULL,
    GREY,
    HEAT,
    INK,
    LACTATE,
    PHOSPHATE,
    PROTON,
    SUGAR,
    adp,
    atp,
    card,
    figure,
    from_tray,
    minus,
    page,
    proton,
    rect,
    sugar,
    tint,
    words,
)


@figure("b2-06-one-step-to-lactate", size=(FULL, 2.25), kind="mechanism",
        alt="The same move as for ethanal, now with pyruvate. A full tray gives its hydrogen with the pair to the middle carbon of pyruvate, the double bond opens to the oxygen, "
            "and the oxygen takes a proton. On the right the empty tray and lactate, which still has its charged end.")
def one_step(c):
    page(c, FULL, 2.25)
    from_tray(c, COO, "lactate", "pyruvate", "from the enzyme")


@figure("b2-06-charges-on-both-sides", size=(FULL, 2.8), kind="drawing",
        alt="Two columns of ions with their charges as small minus signs. Left: glucose none, two ADP with three each, two phosphate with two each, ten in all. "
            "Right: two lactate with one each, two ATP with four each, two water none, ten in all.")
def charges(c):
    page(c, FULL, 2.8)
    sides = ((0.2, "in", ((r"glucose", 1, 0), (r"$\mathrm{ADP^{3-}}$", 2, 3), (r"$\mathrm{HPO_4^{2-}}$", 2, 2))),
             (7.0, "out", ((r"$\mathrm{lactate^-}$", 2, 1), (r"$\mathrm{ATP^{4-}}$", 2, 4), ("water", 2, 0))))
    for x0, head, rows in sides:
        card(c, x0, 0.2, x0 + 6.25, 6.2)
        words(c, x0 + 3.1, 6.65, head, GREY)
        total = 0
        for k, (said, many, each) in enumerate(rows):
            y = 5.45 - 1.4 * k
            words(c, x0 + 0.3, y, f"{many}", pos="right")
            words(c, x0 + 0.8, y, said, pos="right")
            total += many * each
            for i in range(many):
                x = x0 + 3.55 + 1.4 * i
                c.rounded_rect(x - 0.6, y - 0.5, x + 0.6, y + 0.5, 0.14, fill="#F8FAFC", color=GREY, width=0.8)
                for j in range(each):
                    dx, dy = {1: ((0, 0),), 2: ((-0.22, 0), (0.22, 0)), 3: ((-0.3, 0), (0, 0), (0.3, 0)), 4: ((-0.22, 0.2), (0.22, 0.2), (-0.22, -0.2), (0.22, -0.2))}[each][j]
                    minus(c, x + dx, y + dy, 0.13)
                if each == 0:
                    words(c, x, y, "0", GREY)
        assert total == 10, total
        c.segment((x0 + 0.3, 1.75), (x0 + 5.95, 1.75), color=GREY, width=0.8)
        words(c, x0 + 0.3, 0.95, "sum of the charges", pos="right")
        words(c, x0 + 5.6, 0.95, "$-10$", HEAT, "left")
    words(c, 6.72, 3.2, "=", INK)


@figure("b2-06-where-the-acid-comes-from", size=(FULL, 2.9), kind="drawing",
        alt="Two boxes. Left, sugar to lactate: glucose goes in, two lactate come out, and no proton. Right, work: two protons come out. "
            "Two ATP go from the left box to the right one and two ADP with phosphate go back. Under both the sum: one glucose gives two lactate and two protons.")
def two_boxes(c):
    page(c, FULL, 2.9)
    for x0, x1, said, ink in ((2.3, 5.4, "sugar to lactate", SUGAR), (8.6, 11.7, "work", HEAT)):
        c.rounded_rect(x0, 2.4, x1, 6.2, 0.2, fill=tint(ink, 0.92), color=ink, width=1.4)
        words(c, (x0 + x1) / 2, 5.75, said, ink)
    sugar(c, 0.7, 4.3, 0.38)
    words(c, 0.7, 3.55, "glucose", SUGAR)
    c.arrow((1.25, 4.3), (2.2, 4.3), color=SUGAR, width=1.5)
    c.arrow((3.85, 2.35), (3.85, 1.65), color=LACTATE, width=1.5)
    words(c, 3.85, 1.3, "2 lactate", LACTATE)
    words(c, 3.85, 4.3, r"no $\mathrm{H^+}$", PROTON)
    c.arrow((5.5, 5.1), (8.5, 5.1), color=PHOSPHATE, width=1.6)
    c.arrow((8.5, 3.2), (5.5, 3.2), color=GREY, width=1.4)
    for k in (0, 1):
        atp(c, 6.7 + 0.75 * k, 5.65, 0.27, "")
        adp(c, 6.7 + 0.75 * k, 3.72, 0.27, "")
    words(c, 7.05, 4.65, "2 ATP", PHOSPHATE)
    words(c, 7.05, 2.75, "2 ADP and", GREY, size="footnotesize")
    words(c, 7.05, 2.3, "2 phosphate", GREY, size="footnotesize")
    for k in (0, 1):
        proton(c, 9.85 + 0.6 * k, 4.3, 0.2)
    c.arrow((10.15, 2.35), (10.15, 1.65), color=PROTON, width=1.5)
    words(c, 10.15, 1.3, r"2 $\mathrm{H^+}$", PROTON)
    c.segment((0.3, 0.85), (13.1, 0.85), color=GREY, width=0.7)
    words(c, 6.7, 0.4, r"sum of both: 1 glucose gives 2 lactate and 2 $\mathrm{H^+}$")


@figure("b2-06-check-the-acid", size=(FULL, 2.2), kind="drawing",
        alt="Three lines of ions, each with an empty box on both sides for protons. A: pyruvate minus and NADH give lactate minus and NAD plus. "
            "B: ATP four minus and water give ADP three minus and phosphate two minus. C: pyruvate minus gives ethanal and carbon dioxide.")
def lines(c):
    page(c, FULL, 2.2)
    rows = (("A", r"$\mathrm{pyruvate^-}$ + NADH", r"$\mathrm{lactate^-}$ + $\mathrm{NAD^+}$"), ("B", r"$\mathrm{ATP^{4-}}$ + water", r"$\mathrm{ADP^{3-}}$ + $\mathrm{HPO_4^{2-}}$"),
            ("C", r"$\mathrm{pyruvate^-}$", r"ethanal + $\mathrm{CO_2}$"))
    for k, (name, a, b) in enumerate(rows):
        y = 4.6 - 1.75 * k
        words(c, 0.4, y, name)
        for x, said in ((1.0, a), (7.7, b)):
            words(c, x, y, said, pos="right")
            words(c, x + 3.95, y, "+", GREY)
            rect(c, x + 4.2, y - 0.4, x + 5.2, y + 0.4, "white", PROTON, 1.2)
        c.arrow((6.45, y), (7.4, y), color=INK, width=1.4)
