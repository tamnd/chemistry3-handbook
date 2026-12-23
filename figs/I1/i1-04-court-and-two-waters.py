"""I1, Chapter 4, Section 6 and the summary: the eight cards of the trial, and hydrogen with three partners."""

from _i1_04 import (CHI, COLOUR, FIRST, FULL, GAIN, HYDRO, STRUT, card, ions, page, pt, tint)

from chb.figlib import figure

PALE = {"H": HYDRO, "Li": tint(COLOUR["Li"], 0.8), "F": tint(COLOUR["F"], 0.78), "C": tint(COLOUR["C"], 0.8)}


@figure("i1-04-lab-cards", size=(FULL, 4.1), kind="drawing",
        alt="Eight cards in two rows of four. Each has the name of a property and its values for hydrogen, lithium, fluorine and carbon. They are "
            "the eight rows of the table in the lab.")
def lab_cards(c):
    page(c, FULL, 4.1)
    m = lambda s: rf"\mathrm{{{s}}}"                                                     # noqa: E731
    cards = (("outer electrons", ("1 of 2", "1 of 8", "7 of 8", "4 of 8")),
             ("simple ions", ((m("H^-"),), (m("Li^+"),), (m("F^-"),), "hardly any")),
             ("element at 25 °C", ("gas", "metal", "gas", "solid")),
             ("with chlorine", ((m("HCl"),), (m("LiCl"),), (m("ClF"),), (m("CCl_4"),))),
             ("with oxygen", ((m("H_2O"),), (m("Li_2O"),), (m("OF_2"),), (m("CO_2"),))),
             ("price of one electron", tuple((f"{FIRST[s]:.1f}",) for s in PALE)),
             ("gain for one electron", tuple((f"{GAIN[s]:.1f}",) for s in PALE)),
             ("electronegativity", tuple((f"{CHI[s]:.2f}",) for s in PALE)))
    for i, (name, values) in enumerate(cards):
        x, y = 0.1 + 3.33 * (i % 4), 5.35 - 5.2 * (i // 4)
        card(c, x, y, x + 3.2, y + 4.95, color="ink", width=0.9)
        c.label((x + 0.35, y + 4.5), rf"\mathbf{{{i + 1}}}", pos="center")
        c.text((x + 1.75, y + 4.5), STRUT + name, size="footnotesize")
        for j, (s, v) in enumerate(zip(PALE, values, strict=True)):
            u = y + 3.6 - 0.95 * j
            c.rounded_rect(x + 0.15, u - 0.38, x + 3.05, u + 0.38, 0.08, fill=PALE[s], color=None)
            c.label((x + 0.5, u), rf"\mathrm{{{s}}}", pos="center")
            if isinstance(v, tuple):
                c.label((x + 2.0, u), v[0], pos="center")
            else:
                c.text((x + 2.0, u), STRUT + v, size="footnotesize")


@figure("i1-04-summary-hydrogen", size=(FULL, 3.0), kind="drawing",
        alt="Three columns for three partners of hydrogen. With a metal of group 1 or 2 it takes an electron and is the hydride ion in a salt such "
            "as LiH. With a non-metal it shares a pair, as in water. With a metal of the middle block it sits in the gaps between the atoms, as in "
            "palladium. The last row names the section.")
def summary(c):
    page(c, FULL, 3.0)
    heads = (("a metal", "of group 1 or 2"), ("a non-metal", ""), ("a metal", "of the middle block"))
    says = (("takes an electron:", "a salt with the ion H⁻"), ("shares a pair:", "a molecule"), ("sits in the gaps", "of the metal"))
    where = ("4.2", "4.3", "4.2")
    for i in range(3):
        x = 0.1 + 4.45 * i
        card(c, x, 0.1, x + 4.3, 7.5, color="muted")
        m = x + 2.15
        c.text((m, 7.05), STRUT + heads[i][0])
        if heads[i][1]:
            c.text((m, 6.6), STRUT + heads[i][1], size="footnotesize", color="muted")
        c.segment((x + 0.3, 6.25), (x + 4.0, 6.25), color="light", width=0.9)
        c.text((m, 1.95), STRUT + says[i][0], size="footnotesize")
        c.text((m, 1.5), STRUT + says[i][1], size="footnotesize")
        c.text((m, 0.6), STRUT + "Section " + where[i], size="footnotesize", color="muted")
    for i in range(4):
        for j in range(3):
            u, v = 1.0 + 0.84 * i, 5.25 - 0.9 * j
            if (i + j) % 2:
                ions(c, u, v, "Li", 0.21, 1)
            else:
                ions(c, u, v, "H", 0.42, -1)
    pt.molecule(c, (6.7, 4.55), "H2O", r=0.5, turn=0)
    c.label((6.7, 2.85), r"\mathrm{H_2O}", pos="center")
    x0, y0, a = 9.75, 3.0, 0.95
    for j in range(3):
        for i in range(4):
            c.circle((x0 + a * i, y0 + a * j), 0.4, n=48, fill="#B9C0C8", color="ink", width=0.7)
    for i, j in ((0, 0), (1, 1), (2, 0), (2, 1)):
        c.circle((x0 + a * (i + 0.5), y0 + a * (j + 0.5)), 0.17, n=30, fill="white", color="ink", width=0.8)
