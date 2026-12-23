"""P3, Chapter 7, fig:pot-three-pushes. Heat, volume and matter: three pairs of one form."""

from _p3 import ENTROPY, HEAT, WORK, page
from _p3_07 import GIBBS, MATTER, broad, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = (("$T\\,\\mathrm{d}S$", HEAT, ENTROPY, "temperature", "entropy", "hot", "cold"),
        ("$-p\\,\\mathrm{d}V$", WORK, WORK, "pressure", "volume", "pressed", "less pressed"),
        ("$\\mu\\,\\mathrm{d}n$", GIBBS, MATTER, "chemical potential", "amount", "high", "low"))


@figure("p3-07-three-pushes", size=(FULL, 2.75), kind="drawing",
        alt="Three rows. In each two boxes stand side by side. Between a hot and a cold body entropy moves, pushed by the "
            "temperature. Between two gases with a piston volume goes to the gas "
            "with the higher pressure. Between two rooms an amount of matter moves, "
            "pushed by the chemical potential.")
def pushes(c):
    page(c, FULL, 2.75)
    words(c, (1.4, 6.6), "the term", color="mutedtext")
    words(c, (4.6, 6.6), "what pushes", color="mutedtext")
    words(c, (10.2, 6.6), "what moves", color="mutedtext")
    for k, (term, push, move, a, b, left, right) in enumerate(ROWS):
        y = 5.3 - 2.05 * k
        c.text((1.4, y), term)
        words(c, (4.6, y), a, color=push)
        for x, t, s in ((8.0, left, 0.5), (12.3, right, 0.85)):
            c.rounded_rect(x - 1.05, y - 0.6, x + 1.05, y + 0.6, 0.12, color=push, width=0.9, fill=tint(push, s))
            words(c, (x, y), t)
        if k == 1:                                             # a piston between two gases
            c.rounded_rect(9.4, y - 0.6, 9.65, y + 0.6, 0.04, color="ink", width=0.8, fill="#C9CED6")
            for yy in (y + 0.6, y - 0.6):
                c.segment((9.05, yy), (11.25, yy), color=push, width=0.9)
            broad(c, (11.2, y - 0.12), (9.7, y - 0.12), 0.09, move)
        else:
            broad(c, (9.1, y - 0.12), (11.2, y - 0.12), 0.09, move)
        words(c, (10.15 if k != 1 else 10.42, y + 0.3), b, color=move)
