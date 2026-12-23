"""O1, Chapter 3, fig:whe-check-drawings. Three ions with one drawing each: methanoate, ethenolate and nitrate."""

from _o1_03 import molecules, page, put, words

from chb.figlib import FULL, figure

THREE = [molecules.structure("structures/methanoate.yaml"), molecules.structure("structures/ethenolate.yaml"), molecules.structure("structures/nitrate.yaml")]


@figure("o1-03-check-more-drawings", size=(FULL, 1.55), kind="structure",
        alt="Three Lewis structures of ions. A: methanoate, a hydrogen on carbon, a double bond to one oxygen and a minus on the other. B: ethenolate, CH2=CH-O "
            "with a minus on oxygen. C: nitrate, a plus on nitrogen, a double bond to one oxygen and a minus on each of the two others.")
def more(c):
    page(c, FULL, 1.55)
    for name, mol, x in zip("ABC", THREE, (1.0, 5.1, 10.0), strict=True):
        put(c, lambda cc, p, mol=mol: molecules.lewis(cc, mol, p), x, 1.9)
        words(c, x - 0.45, 3.4, name, "mutedtext")
