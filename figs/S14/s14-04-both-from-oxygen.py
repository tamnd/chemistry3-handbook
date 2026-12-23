"""S14, Chapter 4, fig:shr-both-from-oxygen. H2O and H+ make H3O+. One lone pair is used and one stays."""

from _s14_04 import MARK, OXONIUM, Dots, draw, hop, page, words
from chb.figlib import FULL, figure

FREE = Dots([("O", 0, 0), ("H", -1, 0), ("H", 0, -1)], {(0, 1): 1, (0, 2): 1}, [4, 0, 0])
assert FREE.full and OXONIUM.full and FREE.drawn == OXONIUM.drawn == 8


@figure("s14-04-both-from-oxygen", size=(FULL, 1.6), kind="drawing",
        alt="Left, water with two lone pairs on oxygen, and an H with a plus and no electron. A dashed line goes from one lone pair to this "
            "H. Right, oxygen with three lines to H and one lone pair, in brackets with a plus. The new line has another colour.")
def oxonium(c):
    page(c, FULL, 1.6)
    draw(c, FREE, (2.3, 2.1), angles={0: [90, 0]}, new_lone={0: 1})
    c.label((4.6, 2.1), r"\mathrm{H^+}", pos="center")
    hop(c, (2.75, 2.14), (4.3, 2.18), high=0.65)
    c.arrow((5.7, 2.1), (7.2, 2.1), color=MARK, width=1.2)
    draw(c, OXONIUM, (10.2, 2.1), new={(0, 3): 1}, angles={0: [90]}, brackets=True)
    words(c, (2.0, 0.3), "two lone pairs", colour="muted", size="footnotesize")
    words(c, (10.2, 0.3), "one lone pair", colour="muted", size="footnotesize")
