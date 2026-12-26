"""O3, Chapter 2: three views strain."""

from _o3_02_draw import FULL, page, GREY, math, np, tint, words, figure

from chb.figlib import molecules

from chb.figlib import models

COLOURS = "real"

@figure("o3-02-three-views-strain", size=(FULL, 2.2), aspect="auto", kind="three-views",
        alt="Three frames. (a) What you see: a small flame on a burner. (b) What the particles do: a model of cyclopropane, a "
            "triangle of three carbon atoms with two hydrogen atoms on each. (c) What the symbols say: the equation of "
            "burning, and 2091.4 kilojoules for one mole of the whole molecule.")
def three_views_strain(c):
    page(c, FULL, 2.2)
    for k, t in enumerate(("(a) what you see", "(b) what the particles are", "(c) what the symbols say")):
        x = 0.15 + 4.45 * k
        c.rounded_rect(x, 0.75, x + 4.2, 5.35, 0.06, color=GREY, width=0.7)
        words(c, x + 2.1, 0.35, t)
    x = 2.25
    c.polygon([(x - 0.28, 1.1), (x + 0.28, 1.1), (x + 0.28, 2.5), (x - 0.28, 2.5)], fill=tint(GREY, 0.6), color=GREY, width=0.9)
    c.polygon([(x - 0.8, 0.95), (x + 0.8, 0.95), (x + 0.6, 1.15), (x - 0.6, 1.15)], fill=tint(GREY, 0.4), color=GREY, width=0.9)
    for w, h, ink in ((0.42, 2.3, "#F6B73C"), (0.24, 1.2, "#5B8DEF")):
        t = np.linspace(0, 1, 40)
        half = w * np.sin(math.pi * t ** 0.55) ** 0.8 + 0.2 * (1 - t) * (w / 0.42)
        left = [(x - a, 2.52 + h * b) for a, b in zip(half, t)]
        right = [(x + a, 2.52 + h * b) for a, b in zip(half, t)]
        c.polygon(left + right[::-1], fill=ink, color=ink, width=0.4)
    models.molecule(c, molecules.structure("structures/cyclopropane.yaml"), 24, 12, 0.8, (6.7, 3.05))
    words(c, 11.15, 4.35, "$\\mathrm{C_3H_6 + \\frac{9}{2}\\,O_2}$")
    c.arrow((11.15, 3.95), (11.15, 3.4), color="ink", width=0.9)
    words(c, 11.15, 3.05, "$\\mathrm{3\\,CO_2 + 3\\,H_2O}$")
    words(c, 11.15, 2.15, "2091.4 kJ for one mole")
    words(c, 11.15, 1.65, "of the whole molecule", "mutedtext")
