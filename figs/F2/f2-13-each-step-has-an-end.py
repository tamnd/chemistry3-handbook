"""F2, Chapter 13, fig:was-each-step. Five steps of a preparation, what each leaves behind, and the place where it goes."""

from _f2_13 import BLUE, SOLID, SOLVENT, WATER, bag, beaker, glove, jar, paper, sink, tint, waste, words

from chb.figlib import FULL, figure

COLOURS = "real"
STEPS = [("weigh", ["a boat with", "blue dust"]), ("cool in a bath", ["cold water"]), ("filter", ["blue liquid"]), ("rinse", ["acetone,", "a little blue"]), ("tidy up", ["paper,", "gloves"])]
PLACES = [["bag for", "solids"], ["sink"], ["bottle for", "metals"], ["bottle for", "solvents"], ["bag for", "solids"]]


@figure("f2-13-each-step-has-an-end", size=(FULL, 3.15), kind="map",
        alt="Five steps from left to right, each with an arrow down to what is left over and to its place. Weigh: a boat with blue dust, to the bag for solids. Cool in a bath: cold "
            "water, to the sink. Filter: blue liquid, to the bottle for metals. Rinse: acetone with a little blue, to the bottle for solvents. Tidy up: paper and gloves, to the bag "
            "for solids. At the right end an arrow leads to a jar with the product.")
def each_step(c):
    c.view(0, 13.4, 0, 7.0)
    w = 2.36
    for i, ((name, left), place) in enumerate(zip(STEPS, PLACES, strict=True)):
        x = 1.2 + w * i
        c.rounded_rect(x - 1.02, 6.2, x + 1.02, 6.85, 0.1, fill=tint("ink", 0.88), width=0.9)
        words(c, x, 6.52, name)
        c.arrow((x + 1.04, 6.52), (x + w - 1.06, 6.52), width=1.1)
        y = 4.55
        if i == 0:
            c.path([(x - 0.6, y + 0.45), (x - 0.42, y + 0.12), (x + 0.42, y + 0.12), (x + 0.6, y + 0.45)], width=1.1)
            for u in (-0.3, -0.12, 0.05, 0.22, 0.33):
                c.circle((x + u, y + 0.19), 0.045, fill=BLUE, color=None)
        elif i < 4:
            beaker(c, x, y, 0.95, 0.95, 0.55, (WATER, BLUE, WATER)[i - 1], (0.85, 0.4, 0.75)[i - 1])
        else:
            paper(c, x - 0.35, y + 0.35, 0.5)
            glove(c, x + 0.55, y, 0.8)
        c.segment((x, 6.17), (x, 5.68), width=0.8, color="muted")
        words(c, x, 4.2, left)
        c.arrow((x, 3.55 if len(left) > 1 else 3.9), (x, 2.75), width=1.1, color="muted")
        if i in (0, 4):
            bag(c, x, 0.95, 1.1, 1.5)
        elif i == 1:
            m, low = sink(c, x - 0.7, x + 0.7, 2.2, 0.75, level=0.0)
            c.segment((m, low), (m, 0.95), color="ink", width=2.4)
        else:
            waste(c, x, 0.95, 1.15, 1.6, 0.4, (BLUE, SOLVENT)[i - 2])
        words(c, x, 0.62 if len(place) > 1 else 0.62, place, color=(SOLID, WATER, BLUE, SOLVENT, SOLID)[i])
    jar(c, 12.8, 5.95, 0.85, 1.05)
    words(c, 12.75, 5.65, "product")
