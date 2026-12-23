"""O1, Chapter 14, fig:map-problem-way. Four numbers of the map and five empty places."""

from _o1_14 import mol, page, way, words

from chb.figlib import FULL, figure

H = 1.75


@figure("o1-14-problem-way-in-the-map", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A way with four arrows. The first molecule is 2-methylpropane, and after it come four empty boxes. The arrows have "
            "the numbers 1, 11, 6 and 24.")
def problem_way(c):
    page(c, FULL, H)
    mol(c, "2-methylpropane", 0.3, 2.3, 0.85)
    for k, n in enumerate((1, 11, 6, 24)):
        x = 2.15 + 2.85 * k
        way(c, x, 2.3, 0.85)
        c.circle((x + 0.42, 2.85), 0.27, fill="white", color="accent", width=0.9)
        c.text((x + 0.42, 2.85), str(n), color="accent")
        c.rounded_rect(x + 1.05, 1.4, x + 2.65, 3.2, 0.12, color="mutedtext", width=0.9)
        words(c, x + 1.85, 2.3, "?", "mutedtext")
    words(c, 0.3, 0.6, "In the last box two answers are good, one without water and one with it.", "mutedtext", "right")
