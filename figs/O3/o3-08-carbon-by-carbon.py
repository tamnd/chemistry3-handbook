"""O3, Chapter 8, fig:kie-carbon. Isoprene and maleic anhydride with the measured carbon-13 effect at each place."""

from _o3_08 import FULL, HEAVY, bond, figure, general, page, say
A = {1: (0, -1.0), 2: (0, 0), 3: (0.87, 0.5), 4: (0.87, 1.5), 5: (-0.87, 0.5)}
B = {1: (0, 0.5), 2: (0, -0.5), 3: (0.95, -0.81), 4: (1.54, 0), 5: (0.95, 0.81), 6: (1.3, 1.7), 7: (1.3, -1.7)}


@figure("o3-08-carbon-by-carbon", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Isoprene with its five carbon atoms: C1 1.022, C2 no number, C3 1.000, C4 1.019, and the methyl group as the reference. Beside it "
            "maleic anhydride: the two carbon atoms of its double bond have 1.026.")
def by_carbon(c):
    page(c, FULL, 2.35)
    places = {1: (0.87, -0.5), 2: (0, 0), 3: (0, 1.0), 4: (0.87, 1.5), 5: (-0.87, -0.5)}
    _, at = general(c, "[CH2:1]=[C:2]([CH3:5])[CH:3]=[CH2:4]", 3.4, 3.0, places, bond=1.35, letters=(5,), names={5: "CH3"}, middle=True)
    for n, dx, dy, t, ink, pos in ((1, 0.2, -0.1, r"C1: \textbf{1.022}", HEAVY, "right"), (4, 0.2, 0.1, r"C4: \textbf{1.019}", HEAVY, "right"),
                                   (3, -0.25, 0.15, "C3: 1.000", "ink", "left"), (2, -0.2, 0.3, "C2: no number", "mutedtext", "left")):
        p = at(n)
        if ink == HEAVY:
            c.circle(p, 0.15, fill=HEAVY, color=HEAVY, width=0.8)
        say(c, p[0] + dx, p[1] + dy, t, ink, pos)
    say(c, at(5)[0] - 0.3, at(5)[1] - 0.5, "the reference", "mutedtext")
    say(c, 3.4, 0.4, "isoprene")
    _, at = general(c, "[CH:1]1=[CH:2][C:3](=[O:7])[O:4][C:5]1=[O:6]", 10.6, 3.0, B, bond=1.25, middle=True)
    for n in (1, 2):
        c.circle(at(n), 0.15, fill=HEAVY, color=HEAVY, width=0.8)
    say(c, at(1)[0] - 0.3, 3.0, "both", HEAVY, "left")
    say(c, at(1)[0] - 0.3, 2.55, r"\textbf{1.026}", HEAVY, "left")
    say(c, 10.6, 0.4, "maleic anhydride")
