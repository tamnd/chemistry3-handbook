"""P4, Chapter 14, fig:osc-teacher. A photograph of waves in a dish."""

from _p4_14 import FULL, lines, page

from chb.figlib import figure, photo


@figure("p4-14-teacher-page-swing", size=(FULL, 3.3), kind="photograph",
        alt="A photograph of a round glass dish from above. The liquid is red. Pale blue bands run through it, some of them as closed rings, some with "
            "sharp corners where two of them have met.")
def dish(c):
    page(c, FULL, 3.3)
    photo.show(c, photo.read("photos/bz-waves"), width=7.4, at=(0.1, 8.3))
    lines(c, 8.0, 5.6, "red: between the waves", "pale blue: the waves", "They move. The liquid", "stands still.", step=0.8)
