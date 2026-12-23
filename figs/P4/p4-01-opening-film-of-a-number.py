"""P4, Chapter 1, fig:rat-opening. Six frames of the film: the tablet gets smaller and the number falls."""

from _p4_01 import CM, FULL, G1, cup, page

from chb.figlib import figure

FIZZ = (3, 16, 14, 12, 9, 6)
LEFT = (1.0, 0.86, 0.72, 0.58, 0.42, 0.24)


@figure("p4-01-opening-film-of-a-number", size=(FULL, 1.37), kind="story",
        alt="Six pictures of a cup of water on a small scale, ten seconds apart. In each picture the tablet at the bottom is "
            "smaller and bubbles rise. The scale shows 148.90, 148.84, 148.80, 148.75, 148.70 and 148.66 grams.")
def film_strip(c):
    page(c, FULL, 1.37)
    wide = FULL * CM / 6
    for i in range(6):
        x = (i + 0.5) * wide
        c.path([(i * wide + 0.05, 0.62), ((i + 1) * wide - 0.05, 0.62), ((i + 1) * wide - 0.05, 3.42), (i * wide + 0.05, 3.42)],
               closed=True, width=0.5, color="muted")
        cup(c, x, 0.82, 1.05, f"{G1[10 * i]:.2f} g", FIZZ[i], LEFT[i], seed=4 + i)
        c.text((x, 0.26), f"{10 * i} s", pos="center")
