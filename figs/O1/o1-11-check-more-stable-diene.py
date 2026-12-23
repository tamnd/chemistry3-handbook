"""O1, Chapter 11, fig:cjg-check-dienes. Three hexadienes for the check question of Section 11.3."""

from _o1_11 import centred, page, words

from chb.figlib import FULL, figure

H = 1.05


@figure("o1-11-check-more-stable-diene", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three skeletons of six carbon atoms. A: hexa-1,5-diene, a double bond at each end. B: (E)-hexa-1,3-diene. C: (2E,4E)-hexa-2,4-diene.")
def dienes(c):
    page(c, FULL, H)
    for x, name, letter in ((2.6, "hexa-1-5-diene", "A"), (7.2, "3e-hexa-1-3-diene", "B"), (11.6, "2e-4e-hexa-2-4-diene", "C")):
        words(c, x - 1.95, 1.3, letter, "accent")
        centred(c, name, x, 1.3)
