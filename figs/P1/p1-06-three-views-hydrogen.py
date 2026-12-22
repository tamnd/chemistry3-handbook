"""P1, Chapter 6, fig:orb-three-views-hydrogen. A hydrogen atom in three views: the glow of many, the cloud of one, 1s1."""

from chb import orbitals
from chb.figlib import FULL, figure, models, tint

COLOURS = "real"   # dark mode of the site keeps them

assert abs(orbitals.mean_radius(1, 0) - 1.5) < 1e-9 and round(orbitals.energy(1), 2) == -13.61


@figure("p1-06-three-views-hydrogen", size=(FULL, 2.2), kind="three-views",
        alt="Three pictures. A narrow glass tube with a metal cap at each end glows pink. One atom: a round cloud of dots, "
            "dense in the middle and thin outside, with a red point for the nucleus and no edge. The symbols: hydrogen, "
            "1s with a small 1, minus 13.6 electronvolts.")
def three_views_hydrogen(c):
    for x, words in ((1.7, "what you see"), (6.4, "one atom"), (11.1, "what the symbols say")):
        c.text((x, 4.55), words, pos="center", gap=0)
    pink = "#F472B6"
    for w, k in ((0.75, 0.85), (0.5, 0.65)):
        c.rounded_rect(1.7 - w, 0.85, 1.7 + w, 3.35, 0.3, fill=tint(pink, k), width=0, color=None)
    c.rounded_rect(1.5, 0.75, 1.9, 3.45, 0.15, fill=tint(pink, 0.15), width=0.8)
    for y in (0.2, 3.35):
        c.rounded_rect(1.25, y, 2.15, y + 0.6, 0.1, fill="light", width=0.8)
    models.cloud(c, 1, 0, 0, scale=0.55, at=(6.4, 2.1), count=700, axes=0)
    c.circle((6.4, 2.1), 0.06, color=None, fill="#C2410C")
    c.label((11.1, 2.9), r"\mathrm{H}", pos="center")
    c.label((11.1, 2.1), r"1s^1", pos="center")
    c.label((11.1, 1.3), r"-13.6\ \mathrm{eV}", pos="center")
    c.text((1.7, -0.2), "a tube with hydrogen", pos="center", gap=0)
    c.text((6.4, -0.2), "each dot: one measurement", pos="center", gap=0)
    c.text((11.1, -0.2), "name and energy", pos="center", gap=0)
