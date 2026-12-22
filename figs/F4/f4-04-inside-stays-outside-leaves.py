"""F4, Chapter 4, fig:cpx-leaves. Two formula units of the orange salt as a solid and in water."""

from _f4_complex import free, page, small

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-inside-stays-outside-leaves", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="Left, a piece of the solid: two complexes, each a cobalt with six ammonia, packed with six chloride ions. "
            "Right, the same particles in water: the two complexes are whole and turned, and the six chloride ions are apart "
            "from them and from each other.")
def inside_stays(c):
    page(c, FULL, 2.5)
    for x0, x1 in ((0.2, 5.0), (6.6, 13.2)):
        c.rounded_rect(x0, 1.0, x1, 6.0, 0.1, fill="white" if x0 < 1 else "#EFF6FF", width=1.0)
    for x, y in ((1.65, 3.5), (3.55, 3.5)):
        small(c, x, y, ["NH3"] * 6, s=0.68, r=0.23, m=0.2)
    for p in ((0.75, 4.85), (2.6, 4.75), (4.45, 4.85), (0.75, 2.15), (2.6, 2.25), (4.45, 2.15)):
        free(c, p, "Cl", "-")
    c.arrow((5.25, 3.5), (6.35, 3.5), width=1.4)
    c.text((5.8, 3.85), "water")
    small(c, 8.3, 4.4, ["NH3"] * 6, s=0.68, r=0.23, m=0.2, turn=28)
    small(c, 11.4, 2.6, ["NH3"] * 6, s=0.68, r=0.23, m=0.2, turn=-40)
    for p in ((7.1, 5.4), (7.35, 1.75), (9.7, 2.9), (10.25, 5.2), (12.6, 4.6), (9.0, 1.5)):
        free(c, p, "Cl", "-")
    c.text((2.6, 0.5), "in the crystal", color="muted")
    c.text((9.9, 0.5), "in water: 2 large ions and 6 chloride ions", color="muted")
