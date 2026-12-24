"""F6, Chapter 9, fig:crd-doubts-gaps. The eleven question marks of the sheet of 1869 in two colours.

This is the still picture. The moving one is interactive/doubts-and-gaps."""

from _f6_09 import DOUBTED, FULL, GAPS, SLIP, SOFT, SOURCE, figure, page, say, sheet, tint


def look(name):
    if name in GAPS:
        return SOURCE, "white", "dashed"
    if name in DOUBTED:
        return SLIP, tint(SLIP, 0.85), "solid"
    return SOFT, "white", "solid"


@figure("f6-09-doubts-and-gaps", size=(FULL, 3.55), aspect="auto", kind="periodic-table",
        alt="The sheet of 1869 as boxes. Four dashed blue boxes have no symbol: 45, 68, 70 and 180. Seven orange boxes have a symbol and a question mark: Er 56, Y 60, In 75.6, Th 118, Te 128, Au 197 and Bi 210. All other boxes are grey.")
def marks(c):
    page(c, FULL, 3.55)
    sheet(c, 0.05, 8.95, look, w=2.05, gap=0.18)
    for k, (colour, words) in enumerate(((SOURCE, ("blue, four times:", "somebody is missing")), (SLIP, ("orange, seven times:", "somebody is not believed")))):
        say(c, 0.1, 8.4 - 1.1 * k, list(words), pos="right", color=colour)
