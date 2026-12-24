"""I2, Chapter 1, fig:wer-three-views. The yellow salt in three views, with no line between cobalt and ammonia."""

from _i2_01 import YELLOW, crystals, f, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("i2-01-yellow-salt-three-views", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of the yellow salt. What you see: a yellow powder in a closed glass dish. What the particles do: a cobalt with six "
            "ammonia near it and three chlorine a little further away, and no line drawn between any of them. What the symbols say: the "
            "formula of 1890, cobalt chloride with six ammonia, and the words: who is joined to whom?")
def yellow_salt_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    crystals(see, 1.9, 8.1, 2.6, 18, YELLOW, seed=5, s=0.62)
    see.path([(1.2, 4.9), (1.2, 2.5), (8.8, 2.5), (8.8, 4.9)], width=1.3)
    see.path([(0.9, 5.9), (0.9, 5.0), (0.9, 6.0), (9.1, 6.0), (9.1, 5.0)], width=1.3)
    see.text((5, 1.7), "a closed dish,", pos="center", color="muted")
    see.text((5, 0.7), "a yellow powder", pos="center", color="muted")
    do.circle((5, 5.1), 0.8, fill="#CBD5E1", width=1.1)
    do.label((5, 5.1), r"\mathrm{Co}", pos="center", size="footnotesize", tick=True)
    for x, y in ((5.1, 7.1), (3.05, 6.3), (3.0, 4.2), (4.9, 3.1), (6.95, 4.0), (7.0, 6.2)):
        do.circle((x, y), 0.82, fill=tint("#2563EB", 0.76), color="#2563EB", width=1.0)
        do.label((x, y), r"\mathrm{NH_3}", pos="center", size="footnotesize", tick=True)
    for x, y in ((1.0, 7.9), (9.0, 7.9), (8.9, 2.2)):
        do.circle((x, y), 0.74, fill=tint("#15803D", 0.76), color="#15803D", width=1.0)
        do.label((x, y), r"\mathrm{Cl}", pos="center", size="footnotesize", tick=True)
    do.text((5, 0.8), "near, but how held?", pos="center", color="muted")
    symbols.label((5, 6.4), f("CoCl3.6NH3"), pos="center")
    symbols.text((5, 5.3), "written in 1890", pos="center", color="muted")
    symbols.text((5, 3.0), "Who is joined", pos="center")
    symbols.text((5, 2.0), "to whom?", pos="center")
