"""S1, Chapter 3, fig:fee-soft-to-hard. Five things in a row, from the softest to the hardest."""

from _s1 import INK, Art, card, page, thing
from _s1_03 import bread

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-soft-to-hard", size=(FULL, 1.75), kind="drawing",
        alt="Five things in a row: a pillow of cloth, a loaf of bread, a boot of rubber, a spoon of wood and a stone. A long arrow under them goes from the word soft on the left to the "
            "word hard on the right.")
def soft_to_hard(c):
    page(c, FULL, 1.75)
    for k in range(5):
        x = 0.05 + 2.7 * k
        card(c, x, 1.15, x + 2.56, 4.35, fill="#FFF6E3")
        a = Art(c, (x + 1.28, 1.65), 0.95)
        if k == 1:
            bread(a.sub((0, 0.25), 0.88))
        else:
            thing(a.sub((-0.15 if k == 2 else 0, (0.35, 0, 0.1, -0.1, 0.3)[k]), 0.95), *(("pillow", "cloth"), (), ("boot", "rubber"), ("spoon", "wood"), ("stone", "stone"))[k])
    a = Art(c)
    a.word((0.75, 0.48), "soft")
    a.word((12.6, 0.48), "hard")
    a.stroke([(1.75, 0.52), (11.2, 0.52)], INK, 2.4, soft=False)
    a.shape([(11.15, 0.74), (11.65, 0.52), (11.15, 0.3)], INK, INK)
