"""Q1, Chapter 8, fig:hli-three-views-helium. A balloon, one atom with two electrons, and the energy as a sum."""

from _q1_08 import FULL, INK, KINETIC, POTENTIAL, PUSH, cloud, electron, math, np, nucleus, text, tint

from chb.figlib import figure
from chb.figlib.particles import three_views

COLOURS = "real"
H = 2.35
RUBBER = "#C2413B"


@figure("q1-08-three-views-helium", size=(FULL, H), kind="three-views", panels=3,
        alt="Three views of helium. What you see: a red balloon that rises on its string. What the particles do: a nucleus with two protons in a round cloud with two electrons. What the symbols say: "
            "the energy is a sum of motion, two pulls and one push.")
def views(see, do, symbols):
    three_views(see, do, symbols, height=9.0)
    x, y, r = 5.0, 5.6, 2.1
    see.path([(x + r * math.sin(t), y + (1.06 if math.cos(t) > 0 else 1.28) * r * math.cos(t)) for t in np.linspace(0, 2 * math.pi, 120)], closed=True, color="#8F2A25", fill=RUBBER, width=0.9)
    foot = y - 1.28 * r
    see.path([(x, foot), (x - 0.25, foot - 0.35), (x + 0.25, foot - 0.35)], closed=True, color="#8F2A25", fill=RUBBER, width=0.7)
    see.path([(x - 1.2 + 0.24 * math.cos(t), y + 0.8 + 0.6 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], closed=True, color=None, fill=tint(RUBBER, 0.6))
    see.path([(x + 0.3 * math.sin(2.4 * s) * s / 1.4, foot - 0.35 - 1.2 * s) for s in np.linspace(0, 1.7, 50)], color=INK, width=0.9)
    see.arrow((8.6, 4.4), (8.6, 6.8), color=INK, width=1.0)
    cloud(do, 5, 4.6, 1.0, 1.9, far=0.03)
    nucleus(do, 5, 4.6, r=0.3)
    electron(do, 3.3, 5.9, r=0.36)
    electron(do, 6.9, 3.8, r=0.36)
    for y, sign, term, name, col in ((7.4, "", r"-\frac12\nabla_1^2 - \frac12\nabla_2^2", "motion", KINETIC), (4.75, "", r"-\frac{2}{r_1} - \frac{2}{r_2}", "pull", POTENTIAL),
                                     (2.1, "", r"+\frac{1}{r_{12}}", "push", PUSH)):
        text(symbols, 0.7, y, f"${sign}{term}$", col, "right", gap=0)
        text(symbols, 9.4, y, name, col, "left", gap=0)
