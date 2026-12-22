"""P1, Chapter 9, fig:bon-three-parts-of-the-curve. The wall, the slope and the flat end, with the forces."""

from _p1_09 import MARK, PULL, PUSH, energy_at, tint, two_atoms

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

PARTS = ((34, 74, PUSH), (74, 230, PULL), (230, 340, MARK))


@figure("p1-09-three-parts-of-the-curve", size=(FULL, 3.0), kind="graph",
        alt="The curve of two hydrogen atoms in three coloured strips. Left of 74 pm, the wall: arrows on the atoms point "
            "away from each other. From 74 to about 230 pm, the slope: the arrows point to each other. Beyond, the flat "
            "end: the atoms have no arrows.")
def three_parts(c):
    f = ph.Frame(c, (0, 340), (-480, 60), box=(0, 0, 11.6, 4.2))
    f.axes("d", "E", "pm", "kJ/mol", xticks=range(0, 341, 50), yticks=range(-400, 1, 200), grid=False)
    for a, b, colour in PARTS:
        c.polygon([f(a, -480), f(b, -480), f(b, 60), f(a, 60)], fill=tint(colour, 0.9), color="none", width=0, layer=BACK)
    ds = [d for d in (30 + 0.5 * k for k in range(621)) if energy_at(d) <= 55]
    f.curve((ds, [energy_at(d) for d in ds]), color=MARK)
    for d, words, colour, force in ((55, "the wall", PUSH, -0.62), (125, "the slope", PULL, 0.55),
                                    (285, "the flat end", MARK, 0)):
        c.path([f(d, energy_at(d)), (f(d, 0)[0], 4.8)], color="muted", width=0.5)
        f.point(d, energy_at(d), color=colour)
        two_atoms(c, f(d, 0)[0], 5.35, min(d, 230), scale=0.010, force=force)
        c.text((f(d, 0)[0], 6.05), words, pos="above", color=colour, gap=1)
