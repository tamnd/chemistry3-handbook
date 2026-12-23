"""S14, Chapter 4, fig:shr-both-from-nitrogen. NH3 and H+ make NH4+, and the lone pair becomes a shared pair."""

from _s14_04 import AMMONIA, AMMONIUM, MARK, Dots, draw, hop, page, words
from chb.figlib import FULL, figure

assert AMMONIA.drawn == AMMONIUM.drawn == 8
# the hydrogen that comes is the last one of AMMONIUM, above the nitrogen
FREE = Dots([("N", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0)], {(0, 1): 1, (0, 2): 1, (0, 3): 1}, [2, 0, 0, 0])


@figure("s14-04-both-from-nitrogen", size=(FULL, 1.75), kind="drawing",
        alt="Left, ammonia with a lone pair above nitrogen, and an H with a plus and no electron. A dashed line goes from the lone pair to "
            "this H. Right, nitrogen with four lines to H, in brackets with a plus. The line that is new has another colour.")
def ammonium(c):
    page(c, FULL, 1.75)
    draw(c, FREE, (1.9, 2.0), angles={0: [90]}, new_lone={0: 1})
    c.label((4.4, 2.75), r"\mathrm{H^+}", pos="center")
    hop(c, (1.98, 2.48), (4.15, 2.95), high=1.1)
    c.arrow((5.7, 2.1), (7.2, 2.1), color=MARK, width=1.2)
    draw(c, AMMONIUM, (10.2, 2.1), new={(0, 4): 1}, brackets=True)
    words(c, (1.9, 0.3), "nitrogen brings two electrons", colour="muted", size="footnotesize")
    words(c, (10.2, 0.3), "eight electrons, four pairs", colour="muted", size="footnotesize")
