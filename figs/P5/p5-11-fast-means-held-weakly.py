"""P5, Chapter 11, fig:pes-three-views. One electron as a line of a spectrum, as a thing that flies away, and as a sum."""

from _p5 import JUMP, LOST, SHAKE, STRUT, electron, molecule, page, photon, says, tint
from _p5_11 import PHOTON, PRICES, Axis, band, bars, panel

from chb.figlib import FULL, figure


@figure("p5-11-fast-means-held-weakly", size=(FULL, 2.7), kind="three-views",
        alt="Three frames. What you see: the first band of nitrogen on an axis of the motion, one tall line at 5.64 electronvolts and a small one. "
            "What the particles do: a photon meets a molecule of nitrogen and an electron flies away. What the symbols say: a column of 21.22 "
            "electronvolts is a price of 15.58 below and a motion of 5.64 above.")
def three(c):
    page(c, FULL, 2.7)
    for k, words in enumerate(("What you see", "What the particles do", "What the symbols say")):
        panel(c, 0.05 + 4.52 * k, 0.05, 4.37 + 4.52 * k, 6.15, words)
    ax = Axis(c, 0.5, 3.75, 1.35, 5.0, 6.0, (5, 5.5, 6), 1, "motion in eV")
    lines = band("X", 2, 0.03)
    bars(c, ax, [(PHOTON - x, h) for x, h in lines], 3.2, width=2.2)
    c.text((ax(5.64), 4.85), STRUT + "5.64", color=LOST)
    says(c, 4.2, 5.75, "calculated")
    photon(c, (4.85, 2.6), (6.2, 2.6), JUMP, waves=6)
    molecule(c, 6.95, 2.6, "N", "N", bond=0.72)
    c.arrow((7.2, 3.05), (8.0, 4.4), color=LOST, width=1.6, dash="dash dot")
    electron(c, 8.08, 4.55)
    c.text((5.4, 2.1), STRUT + "21.22 eV", pos="below", color=JUMP)
    c.text((7.55, 5.15), STRUT + "5.64 eV", color=LOST)
    c.text((6.75, 1.0), STRUT + r"left behind: $\mathrm{N_2^+}$")
    y0, s = 0.6, 0.225
    top, cut = y0 + s * PHOTON, y0 + s * PRICES["X"]
    c.polygon([(9.6, y0), (10.4, y0), (10.4, top), (9.6, top)], fill=tint(JUMP, 0.8), color=JUMP, width=0.9)
    c.polygon([(10.7, y0), (11.5, y0), (11.5, cut), (10.7, cut)], fill=tint(SHAKE, 0.85), color=SHAKE, width=0.9)
    c.polygon([(10.7, cut), (11.5, cut), (11.5, top), (10.7, top)], fill=tint(LOST, 0.75), color=LOST, width=0.9)
    c.text((10.0, (y0 + top) / 2), "21.22", size="small")
    c.text((11.1, (y0 + cut) / 2), "15.58", size="small")
    c.text((11.1, (cut + top) / 2), "5.64", size="small")
    c.text((11.6, (y0 + cut) / 2), STRUT + "price", pos="right", color=SHAKE)
    c.text((11.6, (cut + top) / 2), STRUT + "motion", pos="right", color=LOST)
    c.text((11.25, 5.8), STRUT + "energies in eV", color="mutedtext")
