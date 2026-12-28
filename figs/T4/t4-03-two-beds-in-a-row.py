"""T4, Chapter 3, Section 3. A hot bed, a cooler, a cool bed: the carbon monoxide and the temperature after each."""

from _t4_03 import ENERGY, FULL, MASS, SHIFT, TUBE, arrow, bed, dry, figure, page, root, says, standard, stream, unit, words
from _t4_numbers import GAS

H = 2.0
WARM = -1000 * standard("shift")[0] / sum(GAS[g][2] * n for g, n in TUBE.items())            # K for one mole of CO that is shifted


def adiabatic(gas, inlet):
    """The temperature after a bed that loses no heat, and the gas."""
    t = root(lambda t: t - inlet - WARM * (gas["CO"] - bed(gas, t)["CO"]), inlet, inlet + 300)
    return t, bed(gas, t)


@figure("t4-03-two-beds-in-a-row", size=(FULL, H), kind="drawing",
        alt="Gas with 15.8 percent carbon monoxide goes at 350 degrees Celsius into a hot bed and leaves at 443 degrees with 4.9 percent. A cooler takes heat out. The gas goes at 200 degrees into a cool bed and leaves at 243 degrees with 0.5 percent.")
def way(c):
    page(c, FULL, H)
    t1, g1 = adiabatic(TUBE, 350)
    t2, g2 = adiabatic(g1, 200)
    assert (round(t1), round(dry(g1, "CO"), 1), round(t2), round(dry(g2, "CO"), 1)) == (443, 4.9, 243, 0.5), (t1, t2, dry(g1, "CO"), dry(g2, "CO"))
    y = 2.95
    hot = unit(c, 3.6, y, ["hot bed", "iron oxide"], w=2.2, h=1.5, colour=ENERGY, strong=True)
    cool = unit(c, 6.75, y, "cooler", w=1.7, h=1.0)
    low = unit(c, 9.9, y, ["cool bed", "copper"], w=2.2, h=1.5, colour=SHIFT, strong=True)
    stream(c, (0.3, y), hot)
    stream(c, hot, cool)
    stream(c, cool, low)
    stream(c, low, (13.2, y))
    for x, t in ((1.4, 350), (5.3, t1), (8.2, 200), (12.1, t2)):
        words(c, x, y + 1.35, f"{t:.0f} °C", colour=ENERGY)
    for x, g in ((1.4, TUBE), (5.3, g1), (12.1, g2)):
        words(c, x, y - 1.35, [f"{dry(g, 'CO'):.1f} percent", "CO"], colour=MASS)
    arrow(c, [(6.75, y - 0.5), (6.75, y - 1.7)], "energy")
    words(c, 6.95, y - 1.2, "heat", pos="right", colour=ENERGY)
    says(c, 13.3, 0.35, "computed: dry gas, no heat lost, each bed at its equilibrium")
