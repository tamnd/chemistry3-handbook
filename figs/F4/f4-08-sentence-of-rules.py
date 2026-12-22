"""F4, Chapter 8, fig:chn-order. The questions of a name in their order, and what each of them settles."""

from _f4_chain import CHAIN, COUNT, SIDE, page, tint

from chb.figlib import FULL, figure

STEPS = ((CHAIN, "1  Which chain is the longest?", "a draw: more double and triple bonds, then more branches", "the stem"),
         (COUNT, "2  From which end are the double and triple bonds lower?", "a draw, or none of them: go on", "the ending"),
         (COUNT, "3  From which end do the branches get the lower set?", "a draw: go on", "the numbers"),
         (SIDE, "4  Which branch is first in the alphabet?", "in a draw its number is the lower one", "the order"))


@figure("f4-08-sentence-of-rules", size=(FULL, 2.75), aspect="auto", kind="map",
        alt="Four boxes under each other, joined by arrows. 1: Which chain is the longest? It gives the stem. 2: From which end are the double and triple "
            "bonds lower? It gives the ending. 3: From which end do the branches get the lower set? It gives the numbers. 4: Which branch is first in the "
            "alphabet? It gives the order of the branches. Under each box stands what to do in a draw.")
def sentence_of_rules(c):
    page(c, FULL, 2.75)
    for k, (colour, ask, draw, gives) in enumerate(STEPS):
        y = 5.55 - 1.65 * k
        c.rounded_rect(0.2, y, 9.9, y + 1.15, 0.1, width=0.9, fill=tint(colour, 0.88), color=colour)
        c.text((0.45, y + 0.78), rf"\strut {ask}", pos="right", gap=0)
        c.text((0.45, y + 0.32), rf"\strut {draw}", pos="right", gap=0, color="mutedtext")
        c.arrow((9.95, y + 0.57), (10.75, y + 0.57), color=colour, width=1.1)
        c.text((10.9, y + 0.57), rf"\strut {gives}", pos="right", gap=0, color=colour)
        if k < 3:
            c.arrow((5.0, y - 0.04), (5.0, y - 0.47), width=1.1)
