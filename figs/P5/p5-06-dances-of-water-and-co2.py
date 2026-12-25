"""P5, Chapter 6, fig:nmd-dances. The three dances of water and the four of carbon dioxide, with computed arrows."""

from _p5 import SHAKE, page, says
from _p5_06 import bend_of_co2, bent, row, straight, water

from chb.figlib import figure


@figure("p5-06-dances-of-water-and-co2", size=(5.3, 3.35), kind="drawing",
        alt="Upper row, water: in the dance in step at 3657 both hydrogen atoms go outward along their bonds. In the bend at 1595 they swing toward and away from each other. In the third dance at 3756 one goes outward and the other inward. "
            "Lower row, carbon dioxide: in step at 1337 both oxygen atoms go outward and the carbon rests. In the bend at 667 the carbon goes up and the ends go down; it is drawn a second time with a dot and crosses for the way to the reader. Against each other at 2349 the carbon goes one way and the ends the other way.")
def dances(c):
    page(c, 5.3, 3.35)
    bend, low, high = water()
    for x, (_, ways), name, words in ((2.4, low, r"$\nu_1$", "in step, 3657"), (6.73, bend, r"$\nu_2$", "bend, 1595"), (11.05, high, r"$\nu_3$", "against each other, 3756")):
        bent(c, x, 7.1, ways=ways, size=1.25)
        c.text((x, 4.95), rf"\strut {name}  {words}", size="small")
    c.segment((0.3, 4.45), (13.1, 4.45), color="light", width=0.7)
    one, two = straight()
    across = bend_of_co2()
    x = 2.6
    row(c, x, 3.4, ways=-one[1][:, 0] if one[1][0, 0] > 0 else one[1][:, 0], size=1.15, times=30.0)
    c.text((x, 2.72), r"\strut $\nu_1$  in step, 1337", size="small")
    x = 9.6
    row(c, x, 3.4, ways=two[1][:, 0] if two[1][1, 0] > 0 else -two[1][:, 0], size=1.15, times=30.0)
    c.text((x, 2.72), r"\strut $\nu_3$  against each other, 2349", size="small")
    x = 2.6
    row(c, x, 1.15, across=across, size=1.15, times=15.0)
    c.text((x, 0.22), r"\strut $\nu_2$  bend, 667", size="small")
    x = 9.6
    spots = row(c, x, 1.15, size=1.15)
    for n, (a, b) in enumerate(spots):
        y = b + 0.55
        c.circle((a, y), 0.15, color=SHAKE, width=1.2)
        if n == 1:
            c.circle((a, y), 0.04, color=SHAKE, width=1.0, fill=SHAKE)
        else:
            for s in (-1, 1):
                c.segment((a - 0.1, y - 0.1 * s), (a + 0.1, y + 0.1 * s), color=SHAKE, width=1.2)
    c.text((x, 0.22), r"\strut $\nu_2$  the same bend, to you and away, 667", size="small")
    says(c, 13.2, 8.25, "computed arrows, measured places in cm$^{-1}$")
