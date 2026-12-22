"""F2, Chapter 6, fig:bat-summary-map. The questions of the chapter in the order in which a chemist asks them, with the answer that each one gives."""

from _f2_06 import COLD, HOT, STEEL, tint

from chb.figlib import FULL, figure

ROWS = (("How warm?", "ice with water, water, oil, or the boiling point of a solvent", COLD), ("What can burn?", "nothing near it is hotter than the vapour can stand", HOT),
        ("Does heat come by itself?", "slowly, and only when the last portion is used up", HOT), ("How do I see it move?", "look at the bar, not at the dial", "#0F6868"),
        ("How does it stop?", "the flask hangs, the bath can go down", STEEL))


@figure("f2-06-summary-choose-heat", size=(FULL, 3.0), aspect="auto", kind="map",
        alt="Five questions under one another, joined by arrows, each with its answer beside it. How warm: ice with water, water, oil, or the boiling point of a solvent. What can burn: nothing near it is hotter than the vapour can stand. "
            "Does heat come by itself: slowly, and only when the last portion is used up. How do I see it move: look at the bar, not at the dial. How does it stop: the flask hangs, the bath can go down.")
def choose(c):
    c.view(0, 16, 0, 7.4)
    for i, (ask, answer, colour) in enumerate(ROWS):
        y = 6.2 - 1.5 * i
        c.rounded_rect(0.1, y, 5.4, y + 1.05, 0.14, fill=tint(colour, 0.86), color=colour, width=1.2)
        c.text((2.75, y + 0.52), r"\strut " + ask, gap=0, color=colour)
        c.text((5.9, y + 0.52), r"\strut " + answer, pos="right", gap=0, size="small")
        if i:
            c.path([(2.75, y + 1.47), (2.75, y + 1.1)], arrow="->", width=1.4)
