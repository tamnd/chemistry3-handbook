"""A2, Chapter 5, fig:ifr-softer-by-resonance. Two drawings of a ketone on a benzene ring, with the double bond C=O and with a single bond."""

from _a2_05 import FULL, INFRARED, RING, benzene, formula, page, text

from chb.figlib import figure

H = 2.3
R, U = 0.866, 0.95


@figure("a2-05-softer-by-resonance", size=(FULL, H), kind="structure",
        alt="Two drawings of one molecule with an arrow with two heads between them. Left, a benzene ring with a C=O and a methyl group. Right, the oxygen atom has one bond and a minus sign, a double bond goes from the ring to the carbon atom, and a plus sign stands at the far side of the ring.")
def softer(c):
    page(c, FULL, H)
    y = 2.75
    chain = [(R, 0.5), (2 * R, 1.0), (2 * R, 2.0, "O", 0.22), (3 * R, 0.5)]
    x = 1.6
    benzene(c, (x, y), unit=U)
    formula(c, (x, y), chain, [(0, 1), (1, 3)], unit=U)
    formula(c, (x, y), chain[1:3], [(0, 1, 2)], unit=U, color=INFRARED, width=1.8)
    c.arrow((5.4, y + 0.3), (7.1, y + 0.3), both=True, width=1.1)
    x = 9.1
    formula(c, (x, y), RING, [(0, 1), (1, 2), (2, 3, 2, -1), (3, 4), (4, 5), (5, 0, 2, -1)], unit=U)
    formula(c, (x, y), [*chain[:2], (2 * R, 2.0, "O$^-$", 0.24), chain[3]], [(0, 1, 2), (1, 3)], unit=U)
    formula(c, (x, y), [chain[1], (2 * R, 2.0, "", 0.24)], [(0, 1)], unit=U, color=INFRARED, width=1.8)
    text(c, x - R * U - 0.3, y - 0.5 * U - 0.2, "$+$", size="normalsize")
    text(c, 2.4, 0.55, "much of this", size="small")
    text(c, 9.9, 0.55, "a little of this", size="small")
