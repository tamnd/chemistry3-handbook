"""O3, Chapter 6: problem map of an ester."""

from _o3_06 import MARK, PASS, page, the_map, words

from chb.figlib import FULL, figure


@figure("o3-06-problem-map-of-an-ester", size=(FULL, 2.6), aspect="auto", kind="phase-map",
        alt="An empty square map. To the right the new bond between C and the O of hydroxide forms, upward the bond between C and OR breaks. The start is below left. The three "
            "other corners have question marks.")
def problem_map_of_an_ester(c):
    page(c, FULL, 2.6)
    at = the_map(c, 4.3, 0.95, 5.0, names=("HO$-$C forms", "C$-$OR breaks"), corners=False)
    words(c, 4.15, 0.6, "start")
    for p in ((0, 1), (1, 0), (1, 1)):
        q = at(*p)
        c.circle(q, 0.26, fill="white", color=PASS, width=1.1, layer=MARK)
        c.text(q, "?", color=PASS, gap=0)
