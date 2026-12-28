"""M3, Chapter 13. Three blades of a turbine with many grains, long grains and one grain."""

from _m3 import FILL, LINE, MAIN, METAL, PULL, arrow, page, says, tint, words
from _m3_13 import blade, cut_to
from _micro import cells, starts

from chb.figlib import FULL, figure


@figure("m3-13-blade-without-borders", size=(FULL, 3.1), kind="drawing",
        alt="Three blades of a turbine side by side, each pulled upwards along its length by a blue arrow. The first has many small "
            "grains with borders in all directions. The second has a few long grains, and all their borders run along the blade. "
            "The third is one single crystal without any border. Below them stand the words: many borders across the pull, only "
            "borders along the pull, no border.")
def views(c):
    page(c, FULL, 3.1)
    for k, (x, t, u) in enumerate(((2.3, "many grains", ["borders across", "the pull"]), (6.7, "long grains", ["borders only", "along the pull"]), (11.1, "one grain", ["no border", "at all"]))):
        body, foot = blade(x, 1.95, h=4.6)
        if k == 0:
            polys = [[(x - 1 + p, 2.5 + q) for p, q in g] for g in cells(starts(46, 2, 4.3, seed=6), 2, 4.3)]
        elif k == 1:
            cuts = (-0.75, -0.4, -0.12, 0.16, 0.4, 0.75)
            polys = [[(x + a, 2.5), (x + b, 2.5), (x + b - 0.03, 6.8), (x + a - 0.03, 6.8)] for a, b in zip(cuts, cuts[1:])]
        else:
            polys = [[(x - 1, 2.5), (x + 1, 2.5), (x + 1, 6.8), (x - 1, 6.8)]]
        for i, g in enumerate(polys):
            g = cut_to(g, body)
            if g:
                c.path(g, closed=True, color=LINE, width=0.9, fill=("#D7DBE0", "#C3C9D1", "#E6E8EB", "#B9C0CA")[(i * 5 + k) % 4], layer=FILL)
        c.path(body, closed=True, color=LINE, width=1.8, layer=MAIN)
        c.path(foot, closed=True, color=LINE, width=1.6, fill=tint(METAL, 0.45), layer=MAIN)
        arrow(c, x - 0.08, 6.65, x - 0.08, 7.45, colour=PULL, width=2.4)
        words(c, x + 1.0, 4.9, t.split(), pos="right")
        words(c, x, 1.25, u, colour="mutedtext")
    says(c, 13.2, 0.25, "drawn")
