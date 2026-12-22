"""F3, Chapter 8, fig:two-cards-with-weights. Fifteen cards: the labels of the list, and one deal by chance."""

import random

from _f3_08 import AIR, COMPOUNDS, FROM_AIR, GAP, GLOBE_GAP, MADE, mean, tint

from chb.figlib import FULL, figure

DECK = [(m, False) for m in COMPOUNDS] + [(m, True) for m in FROM_AIR]
_mixed = DECK[:]
random.Random(1894).shuffle(_mixed)
DEAL = _mixed[:8], _mixed[8:]
DEAL_GAP = mean([m for m, _ in DEAL[1]]) - mean([m for m, _ in DEAL[0]])
assert abs(DEAL_GAP) < 0.1 * GLOBE_GAP                                   # "less than a tenth of the real one"


@figure("f3-08-cards-with-weights", size=(FULL, 2.5), kind="drawing",
        alt="Two rows of fifteen cards, each split into eight cards called compounds and seven cards called air. In the upper "
            "row all light cards lie on the left and all heavy cards on the right, and the gap is 10.6 milligrams. In the "
            f"lower row light and heavy cards are mixed, and the gap is {1000 * DEAL_GAP:.1f} milligrams.")
def cards_with_weights(c):
    for y, hands, words in ((4.0, (DECK[:8], DECK[8:]), "the list"), (0.0, DEAL, "one deal by chance")):
        x = 0.0
        ends = []
        for hand in hands:
            start = x
            for m, air in hand:
                colour = AIR if air else MADE
                c.rounded_rect(x, y, x + 1.02, y + 1.45, 0.12, fill=tint(colour, 0.78), color=colour, width=0.9)
                c.text((x + 0.51, y + 0.72), f"{1000 * (m - 2.29):.1f}", pos="center", size="footnotesize", gap=0)
                x += 1.14
            ends.append((start, x - 0.12))
            x += 0.9
        for (a, b), name in zip(ends, ("called compounds", "called air"), strict=True):
            c.text(((a + b) / 2, y - 0.42), name, pos="center", color="muted", size="footnotesize")
        gap = mean([m for m, _ in hands[1]]) - mean([m for m, _ in hands[0]])
        c.text((0, y + 2.0), f"{words}: gap {1000 * gap:.1f} mg".replace("-", "\u2212"), pos="right", gap=0, color=GAP)
