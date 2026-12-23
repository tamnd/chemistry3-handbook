"""O2, Chapter 4, fig:gri-co2. The propyl reagent and carbon dioxide give butanoic acid: one carbon atom more."""

from _o2 import page
from _o2_04 import go, halo, new, plus, reagent, say, sk

from chb.figlib import FULL, figure

H = 1.2


@figure("o2-04-carbon-dioxide-as-partner", size=(FULL, H), kind="structure",
        alt="Propylmagnesium bromide plus carbon dioxide gives butanoic acid, with the words: then an acid with water, over the arrow. The carbon atom of carbon dioxide has a pale spot, and "
            "the same atom has it in the acid. The new bond is thick.")
def co2(c):
    page(c, FULL, H)
    y = 1.75
    reagent(c, "propylmagnesium-bromide", 1.85, y, 0.68)
    plus(c, 3.95, y)
    d = sk(c, "carbon-dioxide", 5.5, y, 0.85)
    halo(c, d.atom(2), r=0.28)
    go(c, 7.05, y, 1.9, "then acid")
    d = sk(c, "butanoic-acid", 11.2, y, 0.78)
    new(c, d, 3, 4)
    halo(c, d.atom(4), r=0.28)
    for x, words in ((1.85, "3 carbon atoms"), (5.5, "1 carbon atom"), (11.2, "4 carbon atoms")):
        say(c, x, 0.4, words, "mutedtext")
