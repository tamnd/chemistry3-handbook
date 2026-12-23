"""S13, Chapter 9, fig:mos-check-which-first. Two neighbours without names, each with its mass and a fact from the laboratory."""

from _s13 import page
from _s13_09 import PRINTED

from chb.figlib import FULL, figure

CARDS = ((PRINTED["K"], "a soft metal", "its salt with chlorine", r"\mathrm{XCl}"), (PRINTED["Ar"], "a gas", "its salt with chlorine", r"\text{none}"))


@figure("s13-09-check-which-first", size=(FULL, 1.75), kind="drawing",
        alt="Two cards. The first: mass 39.10, a soft metal, its salt with chlorine is XCl. The second: mass 39.95, a gas, its salt with chlorine: none.")
def cards(c):
    page(c, FULL, 1.75)
    m, w, h = 1.27 * FULL, 5.4, 3.9
    for k, (mass, look, words, salt) in enumerate(CARDS):
        x = m + (k - 1) * (w + 0.8) + 0.4
        c.rounded_rect(x, 0.25, x + w, 0.25 + h, 0.15, color="ink", width=1.0, fill="white")
        c.label((x + w / 2, 3.5), rf"\text{{mass }}{mass}", pos="center", size="large")
        c.text((x + w / 2, 2.6), look, pos="center")
        c.text((x + w / 2, 1.65), words + ":", pos="center")
        c.label((x + w / 2, 0.95), salt, pos="center")
