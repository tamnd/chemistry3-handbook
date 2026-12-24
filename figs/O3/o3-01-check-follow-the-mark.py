"""O3, Chapter 1: check follow the mark."""

from _o3_01 import ACID_ION, ALCOHOL, FLAT, R3, frame, general, heavy, page, words

from chb.figlib import FULL, figure


@figure("o3-01-check-follow-the-mark", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Two pairs of products, each an ethanoate ion and ethanol. In pair 1 the small number 18 stands at an oxygen atom of "
            "the ethanoate. In pair 2 it stands at the oxygen atom of the ethanol.")
def check_follow_the_mark(c):
    page(c, FULL, 1.75)
    for k in (0, 1):
        x0 = 0.12 + 6.8 * k
        frame(c, x0, 0.15, x0 + 6.55, 4.3, k=0.97)
        words(c, x0 + 0.45, 3.8, str(k + 1), "mutedtext")
        d, at = general(c, ACID_ION, FLAT, x0 + 0.5, 2.1, bond=0.95)
        words(c, x0 + 3.4, 2.1, "+")
        e, on = general(c, ALCOHOL, {6: (0, -0.25), 7: (R3, 0.25), 8: (2 * R3, -0.25)}, x0 + 3.9, 2.1, bond=0.95)
        heavy(c, on(6) if k else at(6), side=(0.05, -0.45))
