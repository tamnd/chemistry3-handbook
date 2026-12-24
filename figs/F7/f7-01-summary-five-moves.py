"""F7, Chapter 1, fig:kal-summary. One molecule for each of the five kinds of moves."""

from _f7 import IMPROPER, INVERSION, MIRROR, SAME, TURN, _spot, axis, mark, page, plane

from chb.figlib import FULL, figure, models, molecules

FIVE = (("E", SAME, "alanine-l", "alanine", (20, 10), 0.5), ("C_3", TURN, "ammonia", "ammonia", (90, 18), 1.1), (r"\sigma", MIRROR, "water", "water", (52, 14), 1.15),
        ("i", INVERSION, "sulfur-hexafluoride", "sulfur hexafluoride", (28, 18), 0.6), ("S_4", IMPROPER, "methane", "methane", (24, 20), 1.0))


@figure("f7-01-summary-five-moves", size=(FULL, 2.2), kind="molecule-3d",
        alt="Five molecules in a row. Alanine, with nothing drawn into it: do nothing. Ammonia with a blue axis and a triangle: a turn. Water with an orange plane between its two hydrogen atoms: a mirror. Sulfur hexafluoride with a dotted purple line through its middle: the inversion. Methane with a green broken axis and an open square: the improper turn.")
def five(c):
    page(c, FULL, 2.2)
    for k, (name, color, file, words, way, scale) in enumerate(FIVE):
        x = 1.35 + 2.69 * k
        v = (*way, scale, (x, 2.75))
        more = []
        if k == 1:
            more = axis(c, (0, 1, 0), 3, *v, half=1.3)
        elif k == 2:
            more = plane(c, (1, 0, 0), *v, half=1.15, up=(0, 1, 0))
        elif k == 4:
            more = axis(c, (0, 1, 0), 4, *v, half=1.25, improper=True)
        models.molecule(c, molecules.structure(f"structures/{file}.yaml"), *way, scale=scale, at=(x + (0.12 if k == 0 else 0), 2.75), more=more)
        if k == 3:
            for s in (1, -1):
                a, b = (_spot((0, 0, s * r), *v)[0] for r in (1.95, 2.9))
                c.segment(a, b, color=INVERSION, width=1.3, dash="dotted")
        c.label((x - (0.25 if k == 3 else 0), 5.05), name, pos="center", color=color, size="large")
        if k == 3:
            mark(c, (x + 0.25, 5.05), 1, 0.22)
        c.text((x, 0.4), words, size="footnotesize", tick=True)
        if k:
            c.segment((x - 1.345, 0.2), (x - 1.345, 5.4), color="light", width=0.7)
