"""B3, Chapter 14, fig:cpr-own-list. The same twenty letters in the phage and in the list: only the letters behind them differ."""

from _b3 import DNA, EDGE, RIGHT, WRONG, hook, cross, page, tint
from _b3_01 import words
from _b3_14 import BLOCK, REPEAT, TARGET, row
from chb.figlib import FULL, figure

ORANGE, PITCH = "#B45309", 0.42
PHAGE = "GA" + TARGET + "TGG" + "CAGT"
LIST = REPEAT[-2:] + TARGET + REPEAT[:7]


@figure("b3-14-why-not-its-own-list", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Two lines of letters under each other. In the phage twenty blue letters are followed by TGG, with the two G in orange. In the list the same twenty letters are followed by the letters CGA of a grey repeat, with no GG. A hook stands at the first line, with the words: GG is there, the helix opens. A cross stands at the second: no GG, the helix stays shut.")
def own_list(c):
    page(c, FULL, 1.9)
    if LIST[23:25] == "GG" or PHAGE[23:25] != "GG":
        raise ValueError("the two fixed letters are wrong")
    x, blue, grey = 0.65, tint(DNA, 0.82), tint(BLOCK, 0.45)
    for y, text, name in ((3.5, PHAGE, "the DNA of the phage"), (1.35, LIST, "the list in the bacterium")):
        fills = {k: (blue if 2 <= k < 22 else grey if text == LIST else "white") for k in range(len(text))}
        fills.update(dict.fromkeys((23, 24), "#FDE7C8" if text == PHAGE else grey))
        row(c, x, y, text, PITCH, fills=fills, line=EDGE)
        words(c, x, y + 0.62, name, "right")
        c.polygon([(x + 23 * PITCH, y - 0.29), (x + 25 * PITCH, y - 0.29), (x + 25 * PITCH, y + 0.29), (x + 23 * PITCH, y + 0.29)], color=ORANGE, width=1.8, fill=None)
    hook(c, 7.35, 2.87, colour=RIGHT)
    words(c, 7.7, 2.87, "GG is there: the helix opens", "right", RIGHT)
    cross(c, 7.35, 0.6)
    words(c, 7.7, 0.6, "no GG: it stays shut", "right", WRONG)
    words(c, x + 26 * PITCH, 1.97, "a repeat begins", colour=EDGE)
    words(c, x + 12 * PITCH, 2.4, "the same twenty letters", colour=DNA)
