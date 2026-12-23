"""P4, Chapter 10, fig:whl-lines. The derivation of the law of 1907 as a map with its line numbers."""

from _p4_10 import BACK, FORWARD, FULL, HIDDEN, card, page, tint, way

from chb.figlib import figure


@figure("p4-10-seven-lines-to-the-law", size=(FULL, 3.4), kind="map",
        alt="A map of the derivation. Left column: line 1, the balance of the hydrogen atoms, leads to line 2, the concentration of the hydrogen "
            "atoms. Right column: line 3, the balance of the bromine atoms, leads to line 4, their concentration as a root. Both go into the "
            "rate, k3 times H times Br2, in lines 5 and 6. The result in line 7 is the law with the root above and the sum below.")
def lines7(c):
    page(c, FULL, 3.4)
    w = 6.4
    for x, colour, head, n1, first, n2, second in (
            (0.05, FORWARD, "the hydrogen atoms", 1, "\\text{made} = \\text{on} + \\text{back}", 2,
             "[\\mathrm{H}]=\\dfrac{k_2[\\mathrm{Br}][\\mathrm{H_2}]}{k_3[\\mathrm{Br_2}]+k_{-2}[\\mathrm{HBr}]}"),
            (6.95, HIDDEN, "the bromine atoms", 3, "2 \\times \\text{starts} = 2 \\times \\text{ends}", 4,
             "[\\mathrm{Br}]=(k_1/k_{-1})^{1/2}\\,[\\mathrm{Br_2}]^{1/2}")):
        c.text((x + w / 2, 8.35), head, pos="center", color=colour)
        card(c, x, 7.1, x + w, 7.95, colour, tint(colour, 0.92))
        card(c, x, 4.95, x + w, 6.45, colour, tint(colour, 0.92))
        c.text((x + 0.2, 7.52), str(n1), pos="right", gap=0, color="muted")
        c.text((x + 0.2, 5.7), str(n2), pos="right", gap=0, color="muted")
        c.label((x + w / 2 + 0.15, 7.52), first, pos="center")
        c.label((x + w / 2 + 0.2, 5.7), second, pos="center")
        way(c, (x + w / 2, 7.08), (x + w / 2, 6.5), color=colour, width=1.6)
    card(c, 3.0, 2.95, 10.4, 3.9, "ink")
    c.text((3.2, 3.42), "5, 6", pos="right", gap=0, color="muted")
    c.label((6.95, 3.42), "r=k_3[\\mathrm{H}][\\mathrm{Br_2}]", pos="center")
    way(c, (3.4, 4.9), (6.3, 3.95), color=FORWARD, width=1.6)
    way(c, (10.0, 4.9), (7.1, 3.95), color=HIDDEN, width=1.6)
    way(c, (6.7, 2.92), (6.7, 2.35), color="ink", width=1.6)
    card(c, 2.0, 0.1, 11.4, 2.3, BACK, tint(BACK, 0.94))
    c.text((2.2, 1.2), "7", pos="right", gap=0, color="muted")
    c.label((6.85, 1.2), "r=\\dfrac{k_2\\,(k_1/k_{-1})^{1/2}\\,[\\mathrm{H_2}][\\mathrm{Br_2}]^{1/2}}"
            "{1+\\dfrac{k_{-2}}{k_3}\\,\\dfrac{[\\mathrm{HBr}]}{[\\mathrm{Br_2}]}}", pos="center")
