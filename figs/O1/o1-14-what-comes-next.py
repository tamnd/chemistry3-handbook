"""O1, Chapter 14, fig:map-doors. Four doors out of the volume."""

from _o1_14 import INKS, tint, words

from chb.figlib import FULL, figure

H = 2.75
DOORS = (("O2", "C=O and benzene", "What if the poor place", "is carbon of C=O?"),
         ("O3", "tests of mechanisms", "Which story is dead,", "and by which number?"),
         ("A2", "spectra", "How do you see what", "is in the flask?"),
         ("B1", "the molecules of life", "How does an enzyme", "choose one hand?"))


@figure("o1-14-what-comes-next", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four open doors with the names of volumes and a question under each. O2, C=O and benzene: what if the poor "
            "place is the carbon atom of C=O? O3, tests of mechanisms: which story is dead, and by which number? A2, spectra: how do you see "
            "what is in the flask? B1, the molecules of life: how does an enzyme choose one hand?")
def doors(c):
    c.view(0, 2.54 * FULL, 1.05, 1.05 + 2.54 * H)
    for k, (name, about, one, two) in enumerate(DOORS):
        x, ink = 1.75 + 3.33 * k, INKS[k]
        c.polygon([(x - 0.75, 3.1), (x + 0.75, 3.1), (x + 0.75, 6.9), (x - 0.75, 6.9)], fill=tint(ink, 0.88), color=ink, width=1.2)
        c.polygon([(x - 0.75, 3.1), (x - 0.75, 6.9), (x - 0.05, 6.45), (x - 0.05, 2.65)], fill="white", color=ink, width=1.2)
        c.circle((x - 0.2, 4.6), 0.05, fill=ink, color=ink)
        words(c, x + 0.35, 5.1, name, ink)
        words(c, x, 7.5, about, ink)
        words(c, x, 1.9, one)
        words(c, x, 1.45, two)
