"""P1, Chapter 11, fig:sha-three-shapes-of-four. Methane, ammonia and water: four groups each, and three angles."""

from _p1_11b import AMMONIA, METHANE, WATER

from chb.figlib import FULL, domains, figure


@figure("p1-11-three-shapes-of-four", size=(FULL, 1.9), panels=3, share=False, kind="molecule-3d",
        alt="Models of methane, ammonia and water. Methane has four H and the angle 109.5 degrees. Ammonia has one lone "
            "pair on top, three H below and the angle 106.7 degrees. Water has two lone pairs on top, two H below and "
            "the angle 104.5 degrees.")
def three_shapes_of_four(a, b, c):
    domains.molecule(a, METHANE, turn=-28, tilt=14, scale=1.0, angles=[(3, 1, 4)])
    a.caption = "methane, no lone pair"
    domains.molecule(b, AMMONIA, turn=-4, tilt=14, scale=1.0, angles=[(2, 1, 3)])
    b.caption = "ammonia, one lone pair"
    domains.molecule(c, WATER, turn=26, tilt=8, scale=1.0, angles=[(2, 1, 3)])
    c.caption = "water, two lone pairs"
