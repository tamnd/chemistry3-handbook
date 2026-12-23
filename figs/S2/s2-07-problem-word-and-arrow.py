"""S2, Chapter 7, fig:rai-problem-word-and-arrow. Problem: the box with the letters A at the arrow up and B at the lid."""

from _s2 import CM, INK, TABLE, Art, away, ground, page
from _s2_07 import JOINED, rainbox
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-problem-word-and-arrow", size=(FULL, 2.6), kind="drawing",
        alt="A box with water and a cool lid with drops. The letter A stands beside a dashed arrow that goes up from the water. The letter B stands "
            "beside the drops under the lid.")
def problem_word_and_arrow(c):
    page(c, FULL, 2.6)
    h = CM * 2.6 - 0.05
    ground(c, 0.05, 0.05, 13.41, h, floor=1.6, under=TABLE)
    rainbox(Art(c, (6.73, 0.8), 2.0), "cool", [(x, 1.1 * r) for x, r in JOINED])
    away(Art(c), (4.7, 2.1), h=1.9)
    for p, word, e in (((5.75, 3.0), "A", (4.95, 3.0)), ((12.1, 3.3), "B", (9.7, 4.35))):
        Art(c).stroke([p, e], "#5B6472", 1.8, soft=False)
        Art(c).dot(p, 0.42, "#FFFFFF", "#5B6472", 1.4)
        c.text(p, rf"\textbf{{{word}}}", size="LARGE", color=INK)
