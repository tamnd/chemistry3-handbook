"""F4, Chapter 6, fig:dep-methane. Methane as a flat drawing, with wedges and as a model."""

from _f4_06 import bond, clear, group, page, polar

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"


@figure("f4-06-methane-ladder", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="Methane three times. Flat, with four hydrogens at right angles. With two plain lines, a full wedge and a broken "
            "wedge. As a model of balls and sticks. Under them: shows the bonds; shows what is near and far; shows the "
            "angles and needs a model or a screen.")
def methane_ladder(c):
    page(c, FULL, 2.15)
    for x, lines in ((2.1, ((90, "-"), (0, "-"), (180, "-"), (270, "-"))), (6.75, ((205, "-"), (335, "-"), (112, "w"), (60, "h")))):
        o = (x, 3.45)
        box = group(c, o, "C")
        for a, kind in lines:
            end = polar(a, 1.0) + o
            b = group(c, end, "H")
            u = polar(a)
            bond(c, o + clear(o, end, box) * u, end - clear(end, o, b) * u, kind)
    models.molecule(c, molecules.structure("structures/methane.yaml"), turn=25, tilt=12, scale=1.0, at=(11.4, 3.4))
    for x, a, b in ((2.1, "shows which atoms", "are bonded"), (6.75, "shows also what is", "near and what is far"),
                    (11.4, "shows also the angles,", "but nobody can write it")):
        c.text((x, 1.35), a, color="mutedtext")
        c.text((x, 0.9), b, color="mutedtext")
