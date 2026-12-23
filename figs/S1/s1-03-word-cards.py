"""S1, Chapter 3, fig:fee-word-cards. Seven words to point at, and an empty card."""

from _s1 import Art, card, page, thing
from _s1_03 import bark, bent_card, cushion, sock, tile

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = ("soft", "smooth", "bendy", "stretchy", "hard", "rough", "stiff", "")


@figure("s1-03-word-cards", size=(FULL, 2.9), kind="drawing",
        alt="Eight cards. Soft: a cushion. Smooth: a tile. Bendy: a paper card that is bent. Stretchy: a sock that is pulled long. Hard: a stone. Rough: bark. Stiff: a wooden spoon. The last card is empty.")
def word_cards(c):
    page(c, FULL, 2.9)
    for k, w in enumerate(WORDS):
        x, y = 0.05 + 3.38 * (k % 4), 3.73 - 3.68 * (k // 4)
        a = card(c, x, y, x + 3.22, y + 3.55, w, fill="#FFFFFF")
        if k == 0:
            cushion(a.sub((0, 0.6), 0.85))
        elif k == 1:
            tile(a, -1.0, 0.25, 1.0, 2.25)
        elif k == 2:
            bent_card(a.sub((0.05, 0.7), 0.8), 1.3, 0.8)
        elif k == 3:
            sock(a.sub((-1.3, 1.2), 0.75), 1.55)
        elif k == 4:
            thing(a.sub((0, 0.55)), "stone", "stone")
        elif k == 5:
            bark(a, -1.0, 0.25, 1.0, 2.25)
        elif k == 6:
            thing(a.sub((-0.95, 0.35), 1.0, turn=-52), "spoon", "wood")
        else:
            Art(c).stroke([(x + 0.5, y + 0.55), (x + 2.72, y + 0.55)], "#9AA3AF", 1.4, soft=False)
