"""P5, Chapter 6, fig:nmd-half-heavy. The two stretching dances of water and of half heavy water."""

from _p5 import page, says
from _p5_06 import bent, water

from chb.figlib import figure


@figure("p5-06-half-heavy-water", size=(5.3, 2.7), kind="drawing",
        alt="Four molecules with arrows. Upper row, water: at 3657 both hydrogen atoms go outward with equal arrows, and at 3756 one goes outward and the other inward with equal arrows. Lower row, half heavy water with D on the left and H on the right: at 2727 only D moves along its bond, and at 3707 only H moves.")
def half(c):
    page(c, 5.3, 2.7)
    light, mixed = water("H2O"), water("HDO")
    for y, words, dances, ends, places in ((6.05, "H$_2$O", light, ("H", "H"), (3657, 3756)), (2.65, "HDO", mixed, ("H", "D"), (2727, 3707))):
        c.text((0.7, y - 0.4), words, pos="right")
        for x, (_, ways), place in zip((5.0, 10.4), dances[1:], places, strict=True):
            if ways[1 if place != 2727 else 2][1] > 0:
                ways = -ways
            bent(c, x, y, ends=ends, ways=ways, size=1.35)
            c.text((x, y - 1.85), rf"\strut {place}", size="small")
    c.segment((0.5, 3.55), (12.95, 3.55), color="light", width=0.7)
    says(c, 13.2, 0.25, "computed arrows, measured places in cm$^{-1}$")
