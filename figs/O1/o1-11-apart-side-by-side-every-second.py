"""O1, Chapter 11, fig:cjg-three-kinds. Three dienes of five carbon atoms: the places of the two double bonds."""

from _o1_11 import centred, page, words

from chb.figlib import FULL, figure

H = 1.6


@figure("o1-11-apart-side-by-side-every-second", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three skeletons. Penta-1,2-diene: two double bonds at one carbon atom, on a straight line. (E)-Penta-1,3-diene: double, single, double. "
            "Penta-1,4-diene: two single bonds between the double bonds.")
def kinds(c):
    page(c, FULL, H)
    for x, name, text, kind in ((2.2, "penta-1-2-diene", "penta-1,2-diene", "side by side"),
                                (6.7, "3e-penta-1-3-diene", "(E)-penta-1,3-diene", "every second"),
                                (11.2, "penta-1-4-diene", "penta-1,4-diene", "apart")):
        words(c, x, 3.65, kind, "accent")
        centred(c, name, x, 2.35)
        words(c, x, 0.95, text, "mutedtext")
