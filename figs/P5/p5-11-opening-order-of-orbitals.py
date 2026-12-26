"""P5, Chapter 11, fig:pes-opening. The ladder of the outer electrons of nitrogen with a question mark."""

from _p5 import GREY, LOST, STRUT, page, tint
from _p5_11 import pair

from chb.figlib import FULL, figure

LEVELS = ((4.75, r"$\sigma$", 1), (3.75, r"$\pi$", 2), (2.2, r"$\sigma^*$", 1), (0.6, r"$\sigma$", 1))


@figure("p5-11-opening-order-of-orbitals", size=(FULL, 2.3), kind="drawing",
        alt="A ladder of four levels with ten electrons as arrows. From the top: sigma, two equal pi levels, sigma star and sigma. "
            "Beside it stands a large question mark with the words who has seen this order.")
def opening(c):
    page(c, FULL, 2.3)
    c.arrow((0.7, 0.2), (0.7, 5.6), color=GREY, width=1.0)
    c.text((0.9, 5.45), STRUT + "energy", pos="right", color="mutedtext")
    for y, name, n in LEVELS:
        for k in range(n):
            x = 4.0 + (k - (n - 1) / 2) * 1.9
            c.segment((x - 0.75, y), (x + 0.75, y), width=1.6)
            pair(c, x, y, colour=LOST)
        c.text((6.1, y), name, pos="right", size="large")
    c.rounded_rect(8.0, 0.9, 13.0, 4.9, 0.2, color=GREY, width=0.8, fill=tint(GREY, 0.92))
    c.text((10.5, 3.7), r"\textbf{?}", size="Huge")
    c.text((10.5, 2.35), STRUT + "Who has seen")
    c.text((10.5, 1.8), STRUT + "this order?")
