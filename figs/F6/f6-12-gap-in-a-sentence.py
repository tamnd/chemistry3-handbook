"""F6, Chapter 12, fig:brd-gap. The sentence of 29 July 1899, and the three places on which people argued later."""

from _f6_12 import FULL, SLIP, box, figure, page, paper, say

LINES = ["The Contracting Powers", "agree to abstain from the use", "of projectiles", "the object of which", "is the diffusion of asphyxiating", "or deleterious gases."]
ASK = ((1, ["only among those", "who signed?"]), (3, ["only what is shot?"]), (4, ["what if it has a", "second object?"]))


@figure("f6-12-gap-in-a-sentence", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="An old page with the sentence: The Contracting Powers agree to abstain from the use of projectiles the object of which is the diffusion of asphyxiating or deleterious gases. Three lines are marked. "
            "To the right stand three questions: only among those who signed? only what is shot? what if it has a second object?")
def gap(c):
    page(c, FULL, 2.2)
    at = paper(c, 0.1, 0.1, 7.6, 5.5, LINES, "The Hague, 29 July 1899", tuple((k, SLIP) for k, _ in ASK), 0.7, "small")
    for (k, words), y in zip(ASK, (4.85, 3.35, 1.75), strict=True):
        box(c, 9.4, y - 0.55, 13.35, y + 0.55, SLIP, "white", 1.1)
        say(c, 11.37, y + (0.21 if len(words) == 2 else 0), words, color=SLIP, size="small", lead=0.44)
        c.path([(7.75, at[k]), (9.35, y)], color=SLIP, width=1.2, arrow="->")
