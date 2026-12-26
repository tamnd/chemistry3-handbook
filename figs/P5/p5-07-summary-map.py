"""P5, Chapter 7, fig:ram-summary-map. Infrared light and Raman light as partners, row for row."""

from _p5 import SHAKE, STRUT, page
from _p5_ideas import box

from chb.figlib import figure

ROWS = (("takes a photon", "the event", "changes a passing photon"), ("the dipole", "must change", "the softness of the cloud"),
        ("one step", "turning", "two steps"), ("line where the step is", "place", "line beside the lamp"),
        ("glass and water", "in the way", "a glow, and little light"))


@figure("p5-07-summary-map", size=(5.3, 3.1), kind="map",
        alt="Two columns of boxes with a word between them in each row. Infrared light on the left, Raman light on the right. The event: takes a photon, changes a passing photon. Must change: the dipole, the softness of the cloud. Turning: one step, two steps. Place: line where the step is, line beside the lamp. In the way: glass and water, a glow and little light. At the foot: a molecule with a centre shows each dance in one of them at most.")
def partners(c):
    page(c, 5.3, 3.1)
    c.text((2.75, 7.4), STRUT + r"\textbf{infrared light}")
    c.text((10.6, 7.4), STRUT + r"\textbf{Raman light}", color=SHAKE)
    for k, (left, word, right) in enumerate(ROWS):
        y = 6.55 - 1.15 * k
        box(c, 2.75, y, 4.6, 0.8, left)
        box(c, 10.6, y, 5.0, 0.8, right, colour=SHAKE)
        c.text((6.58, y), STRUT + word, size="small", color="mutedtext")
        c.segment((5.12, y), (5.45, y), color="light", width=0.9)
        c.segment((7.7, y), (8.03, y), color="light", width=0.9)
    c.text((6.73, 0.75), STRUT + "A molecule with a centre shows each dance in one of them at most.")
