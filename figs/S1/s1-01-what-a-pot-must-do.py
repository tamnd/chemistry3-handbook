"""S1, Chapter 1, fig:cho-what-a-pot-must-do. The three jobs of a pot, as three small pictures."""

from _s1 import INK, MATERIALS, PEOPLE, TEA, Art, box, page, pot, shadow, spline, steam, tube

from chb.figlib import FULL, figure

COLOURS = "real"
JOBS = ("holds tea", "stays hard", "cool handle")


@figure("s1-01-what-a-pot-must-do", size=(FULL, 2.0), kind="drawing",
        alt="Three pictures of a white teapot with a blue line. One: the pot is cut open, and brown tea stands in it. Two: the pot is full of hot tea, "
            "steam comes out, and its shape is the same as before. Three: a hand holds the handle.")
def what_a_pot_must_do(c):
    page(c, FULL, 2.0)
    for k, job in enumerate(JOBS):
        x = 2.25 + 4.48 * k
        Art(c).shape(box(x - 2.1, 0.05, x + 2.1, 5.0, 0.3), "#FFF6E3", "#C9B99C", 1.0)
        a = Art(c, (x + (0, -0.12, 0.2)[k], 1.45), 0.74)
        shadow(a, 1.9, 0.03)
        pot(a, "pottery")
        if k == 0:                                          # a window in the pot shows the tea
            a.shape(spline([(-1.1, 0.35), (0, 0.18), (1.1, 0.35), (1.22, 0.9), (1.05, 1.6), (0, 1.8), (-1.05, 1.6), (-1.22, 0.9)]), "#F1E7D2", MATERIALS["pottery"][1], 1.0)
            a.shape(spline([(-1.08, 0.38), (0, 0.22), (1.08, 0.38), (1.17, 0.8), (1.1, 1.3), (1.1, 1.3), (-1.1, 1.3), (-1.1, 1.3), (-1.17, 0.8)]), TEA, "#8A5216", 1.0)
        elif k == 1:
            steam(a, (2.35, 2.2), 2, 1.0)
        else:
            v = PEOPLE["grandfather"]
            a.shape(tube([(-2.62, 0.2), (-2.3, 0.75)], 0.75, 0.6), v["top"])
            a.shape(spline([(-2.55, 0.9), (-2.45, 1.7), (-1.95, 1.75), (-1.8, 1.45), (-1.95, 1.0), (-2.1, 0.75)]), v["skin"], INK, 1.1)
            for y in (1.05, 1.28, 1.5):
                a.stroke([(-2.15, y), (-1.85, y + 0.03)], INK, 0.9, soft=False)
        Art(c).word((x, 0.62), job)
