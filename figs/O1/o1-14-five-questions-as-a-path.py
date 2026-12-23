"""O1, Chapter 14, fig:map-gates. The five questions as gates on one path."""

from _o1_14 import page
from _o1_ideas import INKS, gates

from chb.figlib import FULL, figure

H = 1.75


@figure("o1-14-five-questions-as-a-path", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A path with five gates. Gate 1, electrons: which pairs are rich? Gate 2, places: where can a pair go? Gate 3, "
            "charges: what is left behind? Gate 4, shape: can the two ends meet? Gate 5, hill: which pass is the lowest? The "
            "path goes on behind the last gate.")
def five_questions(c):
    page(c, FULL, H)
    gates(c, 0.3, 12.7, 2.75, [["which pairs", "are rich?"], ["where can", "a pair go?"], ["what is", "left behind?"],
                              ["can the two", "ends meet?"], ["which pass", "is lowest?"]], INKS, words=["electrons", "places", "charges", "shape", "hill"])
