"""S1, Chapter 1, fig:cho-good-pot-bad-pot. Two pots and three jobs, with empty boxes for the ticks of the child."""

from _s1 import Art, box, page, pot, shadow

from chb.figlib import FULL, figure

COLOURS = "real"
JOBS = ("holds tea", "stays hard", "cool handle")


@figure("s1-01-good-pot-bad-pot", size=(FULL, 2.5), kind="drawing",
        alt="A table to fill in. Over its two columns stand a white pottery pot and a brown chocolate pot. Its three rows are: holds tea, stays hard, "
            "cool handle. The six boxes are empty.")
def good_pot_bad_pot(c):
    page(c, FULL, 2.5)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, 6.3, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    for k, m in enumerate(("pottery", "chocolate")):
        x = 7.1 + 4.1 * k
        p = Art(c, (x, 4.35), 0.62)
        shadow(p, 1.9, 0.03)
        pot(p, m)
        for n in range(3):
            y = 3.05 - 1.2 * n
            a.shape(box(x - 0.45, y - 0.45, x + 0.45, y + 0.45, 0.12), "#FFFFFF", "#5B6472", 1.6)
    for n, job in enumerate(JOBS):
        y = 3.05 - 1.2 * n
        a.word((2.6, y), job)
        if n:
            a.stroke([(0.4, y + 0.6), (13.06, y + 0.6)], "#D8C7A6", 1.0, soft=False)
