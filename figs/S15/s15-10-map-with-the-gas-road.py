"""S15, Chapter 10, fig:lit-map-with-the-gas-road. The map of Chapter 3 with the road for gases."""

from _s15 import MARK, page
from _s15_10 import place, road, words

from chb.figlib import FULL, figure


@figure("s15-10-map-with-the-gas-road", size=(FULL, 2.35), kind="map",
        alt="A map with four places. In the middle the moles, n. Left the mass m: from the moles times M, back divided by M. Right the number of particles N: times and divided by the Avogadro constant. Below the moles, new, the volume V of a gas: times and divided by the volume of one mole.")
def draw(c):
    page(c, FULL, 2.35)
    n = place(c, 6.73, 4.35, ["moles", "$n$"], strong=True)
    road(c, n, place(c, 1.5, 4.35, ["mass", "$m$ in g"]), r"\times\,M", r"\div\,M")
    road(c, n, place(c, 11.96, 4.35, ["particles", "$N$"]), r"\times\,N_\mathrm{A}", r"\div\,N_\mathrm{A}")
    road(c, n, place(c, 6.73, 0.85, ["volume of a gas", "$V$ in L"], new=True, w=3.6), r"\times\,V_\mathrm{m}", r"\div\,V_\mathrm{m}")
    words(c, 3.0, 0.95, ["at 25 °C and 1 bar:", r"$V_\mathrm{m} = 24.79$ L/mol"], color=MARK)
