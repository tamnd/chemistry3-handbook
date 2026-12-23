"""O1, Chapter 10, fig:alk-check-hand. Three additions of bromine with a gap in each."""

from _o1_10 import GREY, box, mid, page, way, words

from chb.figlib import FULL, figure

H = 3.0
LINES = [(None, "2-3-dibromobutane-meso"), ("cyclopentene", None), ("2z-but-2-ene", None)]


@figure("o1-10-check-which-hand", size=(FULL, H), kind="drawing",
        alt="Three lines. First: an empty box and Br2 give the meso form of 2,3-dibromobutane. Second: cyclopentene and Br2 give an empty box. Third: (Z)-but-2-ene and Br2 "
            "give an empty box.")
def check(c):
    page(c, FULL, H)
    for k, (left, right) in enumerate(LINES):
        y = 6.35 - 2.5 * k
        words(c, 0.5, y, str(k + 1), GREY)
        for x, record in ((3.2, left), (10.0, right)):
            if record:
                mid(c, record, x, y, bond=0.72)
            else:
                box(c, x, y, 2.6, 1.5, "?")
        way(c, 5.9, y, 1.2)
        words(c, 6.5, y + 0.35, r"$\mathrm{Br_2}$")
    words(c, 12.35, 6.35, r"\textit{meso}", GREY)
