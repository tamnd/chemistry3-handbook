"""T6, Chapter 6, fig:rwy-questions-before-larger. A card with seven questions before a vessel gets larger."""

from _t6 import GREY, REMOVED, page, panel, tint, words
from _t6_06 import BLUE

from chb.figlib import FULL, figure


@figure("t6-06-questions-before-larger", size=(FULL, 3.35), kind="drawing",
        alt="A card with seven numbered questions. 1 How much heat, if all of it reacts at once? 2 How warm does it get, and what "
            "else begins there? 3 What does the wall take from each litre in the new size? 4 How near is the edge on the warmest "
            "day? 5 What if the power, the pump or the stirrer stops? 6 Where does the pressure go, and who stands there? 7 Who "
            "outside knows, and who may say stop? Beside each question stands the section or the volume with the idea.")
def views(c):
    page(c, FULL, 3.35)
    panel(c, 0.15, 0.15, 13.3, 8.35, "Before it gets larger")
    ROWS = (("How much heat, if all of it reacts at once?", "Chapter 5"), ("How warm does it get, and what else begins there?", "Section 6.3"), ("What does the wall take from each litre in the new size?", "Section 6.1"), ("How near is the edge on the warmest day?", "Section 6.3"), ("What if the power, the pump or the stirrer stops?", "Section 6.6"), ("Where does the pressure go, and who stands there?", "Section 6.5"), ("Who outside knows, and who may say stop?", "Sections 6.5, 6.6"))
    assert len(ROWS) == 7
    for k, (q, where) in enumerate(ROWS):
        y = 7.05 - 1.0 * k
        c.circle((0.75, y), 0.27, color=REMOVED, width=1.3, fill=BLUE)
        words(c, 0.75, y, str(k + 1), colour=REMOVED)
        words(c, 1.3, y, q, pos="right", gap=0)
        words(c, 13.0, y, where, pos="left", gap=0, colour="mutedtext")
        if k < 6:
            c.segment((0.45, y - 0.5), (13.0, y - 0.5), color=tint(GREY, 0.6), width=0.6)
