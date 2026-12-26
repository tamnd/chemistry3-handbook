"""O2, Chapter 4, fig:gri-three-kinds. One giver with three carbon atoms and three partners: a primary, a secondary and a tertiary alcohol."""

from _o2 import page
from _o2_04 import go, halo, new, plus, reagent, say, sk

from chb.figlib import FULL, figure

H = 3.15
LINES = (("formaldehyde", "methanal", "butan-1-ol", (3, 4), "primary"), ("ethanal", "ethanal", "pentan-2-ol", (3, 4), "secondary"),
         ("acetone", "acetone", "2-methylpentan-2-ol", (3, 4), "tertiary"))


@figure("o2-04-three-kinds-of-alcohol", size=(FULL, H), kind="structure",
        alt="Three lines. In each one the skeleton of propylmagnesium bromide stands at the left, then a partner, then an arrow with the words: then water. Methanal gives butan-1-ol, a "
            "primary alcohol. Ethanal gives pentan-2-ol, a secondary alcohol. Acetone gives 2-methylpentan-2-ol, a tertiary alcohol. The new bond is thick, and the carbon atom with OH "
            "has a pale spot.")
def three_kinds(c):
    page(c, FULL, H)
    for k, (partner, word, alcohol, bond, kind) in enumerate(LINES):
        y = 6.95 - 2.6 * k
        reagent(c, "propylmagnesium-bromide", 1.75, y, 0.62)
        plus(c, 3.65, y)
        sk(c, partner, 4.9, y, 0.66)
        say(c, 4.9, y - 1.05, word, "mutedtext")
        go(c, 6.2, y, 1.7, "then water")
        d = sk(c, alcohol, 9.75, y, 0.7)
        new(c, d, *bond)
        halo(c, d.atom(4))
        say(c, 12.35, y, kind)
        if k < 2:
            c.segment((0.3, y - 1.4), (13.1, y - 1.4), color="light", width=0.7)
