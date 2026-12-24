"""O2, Chapter 4, fig:gri-check-apart. Three alkenes to take apart."""

from _o2 import page
from _o2_04 import say, sk, tag

from chb.figlib import FULL, figure

H = 1.2


@figure("o2-04-check-take-an-alkene-apart", size=(FULL, H), kind="drawing",
        alt="Three skeletons. A is a ring of six with a double bond to a CH2 group outside. B is a chain of five carbon atoms with the double bond between the second and the third. C is a chain "
            "of six with the double bond at the end.")
def check(c):
    page(c, FULL, H)
    for x, name, words, letter in ((2.0, "methylidenecyclohexane", "methylidenecyclohexane", "A"), (6.6, "2e-pent-2-ene", "pent-2-ene", "B"), (11.0, "hex-1-ene", "hex-1-ene", "C")):
        d = sk(c, name, x, 1.75, 0.7)
        tag(c, letter, min(p[0] for p in d.at) - 0.55, 2.4)
        say(c, x, 0.32, words, "mutedtext")
