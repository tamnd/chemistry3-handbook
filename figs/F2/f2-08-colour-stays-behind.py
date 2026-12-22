"""F2, Chapter 8, fig:dis-colour-stays-behind. A still with blue water in the flask; the drops at the other end are clear."""

from _f2_08 import DYE, note, still

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-08-colour-stays-behind", size=(FULL, 3.6), kind="apparatus",
        alt="A still. On the left a round flask with a blue liquid stands in a bath on a hot plate. A tube leads from its top to the right and down through a condenser. "
            "At the low end a clear drop falls into a flask with a little clear liquid.")
def colour_stays_behind(c):
    c.view(-12.5, 26.0, -8.0, 23.2)
    s = still(c, inside=110, collected=14)
    note(c, (4.8, 5.6), "blue", (2.4, 2.6), color=DYE)
    note(c, (s.end[0] + 3.0, s.end[1] - 1.1), "clear", (s.end[0] + 0.4, s.end[1] - 1.1))
