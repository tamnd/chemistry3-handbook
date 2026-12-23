"""S13, Chapter 11, fig:fam-three-views-argon. Argon as you see it, as particles, and as symbols."""

from _s13_11 import ball, card

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

assert f"{card('Ar').price:.1f}" == "15.8"
AT = ((1.4, 8.0), (4.3, 6.9), (7.9, 8.2), (2.2, 4.9), (6.2, 4.6), (8.8, 5.6), (1.3, 1.9), (4.3, 2.4), (7.7, 1.9))


@figure("s13-11-three-views-argon", size=(FULL, 2.7), panels=3, kind="three-views",
        alt="Argon in three views. What you see: a closed glass tube with a thin gas glows red-violet when a current flows. What the particles do: "
            "nine argon atoms fly about, and each one is by itself. What the symbols say: Ar, with 2, 8 and 8 electrons in its shells, and "
            "15.8 electronvolts for the first electron.")
def argon(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    see.rounded_rect(0.9, 4.2, 9.1, 6.2, 0.95, color="ink", width=1.0, fill=tint("#A21CAF", 0.8))
    see.path([(2.0, 5.2), (3.2, 5.5), (4.6, 4.95), (6.0, 5.5), (7.4, 4.95), (8.0, 5.2)], color="#A21CAF", width=6.0)
    for x0, x1 in ((0.1, 1.9), (8.1, 9.9)):
        see.segment((x0, 5.2), (x1, 5.2), color="ink", width=1.6)
    see.text((5, 7.3), "a glass tube", pos="center", size="footnotesize")
    see.text((5, 3.1), "a current flows,", pos="center", size="footnotesize")
    see.text((5, 2.2), "and the gas glows", pos="center", size="footnotesize")
    for x, y in AT:
        ball(do, x, y, "Ar", 0.72)
    symbols.label((5, 7.4), r"\mathrm{Ar(g)}", pos="center")
    symbols.label((5, 5.2), r"\text{2, 8, 8}", pos="center")
    symbols.label((5, 3.0), r"E_1 = 15.8\ \mathrm{eV}", pos="center", size="footnotesize")
