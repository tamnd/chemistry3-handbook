"""F4, Chapter 6, fig:dep-names. Four positions of butane on the circle, with the angle and the names."""

from _f4_06 import page

from chb.figlib import FULL, figure, molecules

FOUR = ((0, "eclipsed", "syn"), (60, "staggered", "gauche"), (120, "eclipsed", ""), (180, "staggered", "anti"))


@figure("f4-06-four-names-of-angle", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four circles for butane. At 0 degrees the two CH3 groups are one behind the other: eclipsed, syn. At 60 degrees "
            "they are neighbours: staggered, gauche. At 120 degrees a CH3 covers an H: eclipsed. At 180 degrees they are "
            "opposite: staggered, anti.")
def four_names_of_angle(c):
    page(c, FULL, 1.75, low=0.75)
    mol = molecules.structure("structures/butane.yaml")
    for k, (angle, first, second) in enumerate(FOUR):
        x = 1.75 + 3.33 * k
        molecules.newman(c, mol, (2, 3), (1, 4), angle, at=(x, 3.75), r=0.5, highlight=(1, 4))
        c.text((x, 2.05), f"{angle}°")
        c.text((x, 1.55), first)
        if second:
            c.text((x, 1.1), second, color="mutedtext")
