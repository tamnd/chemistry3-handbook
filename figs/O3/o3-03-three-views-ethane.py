"""O3, Chapter 3: three views ethane."""

from _o3_03 import height
from _o3_03_draw import FULL, page, axes, balls, EMPTY_INK, ethane, FULL_INK, GREY, math, measured, np, words, figure

COLOURS = "real"

@figure("o3-03-three-views-ethane", size=(FULL, 2.35), aspect="auto", kind="three-views",
        alt="Three frames. (a) What you see: a glass flask that looks empty, with ethane gas. (b) What the particles are: a "
            "model of ethane on its way over the top. (c) What the symbols say: the curve of the energy with three hills of "
            "12.5 kilojoules per mole.")
def three_views_ethane(c):
    page(c, FULL, 2.35)
    for k, t in enumerate(("(a) what you see", "(b) what the particles are", "(c) what the symbols say")):
        x = 0.15 + 4.45 * k
        c.rounded_rect(x, 0.75, x + 4.2, 5.75, 0.06, color=GREY, width=0.7)
        words(c, x + 2.1, 0.35, t)
    a = np.linspace(math.radians(112), math.radians(428), 60)
    glass = [(2.25 + 1.25 * math.cos(v), 2.6 + 1.25 * math.sin(v)) for v in a]
    c.path([(1.78, 5.0), (1.78, 4.0), *glass, (2.72, 4.0), (2.72, 5.0)], color=GREY, width=1.3)
    c.rounded_rect(1.72, 4.8, 2.78, 5.2, 0.08, fill="#C8A27A", color="#8A6A2B", width=0.8)
    words(c, 2.25, 2.6, "a gas", "mutedtext")
    words(c, 2.25, 1.05, "no colour", "mutedtext")
    atoms, bonds = ethane(22)
    balls(c, atoms, bonds, 38, 12, 0.95, (6.7, 3.6))
    words(c, 6.7, 1.2, "22° from the top", "mutedtext")
    at = axes(c, (9.95, 12.95, 1.75, 4.6), (0, 360), (0, 15), [0, 120, 240, 360], [0, 12.5], "", "")
    t = np.linspace(0, 360, 181)
    c.path([at(u, v) for u, v in zip(t, height(t))], color=FULL_INK, width=1.5)
    words(c, 11.4, 1.05, "angle, degrees")
    words(c, 9.3, 5.2, "energy, kJ/mol", pos="right")
    measured(c, *at(22, float(height(22))), colour=EMPTY_INK, r=0.09)
