"""P6, Chapter 5, fig:stp-awake. The share of its full heat that each motion takes, for five molecules at three temperatures."""

from _p6_05 import ENERGY, FULL, GREY, MANY, SMALL, TEX, THETA_R, THETA_V, WAY, exp, page, part, rotor, shaking, words

from chb.figlib import figure


def turning(g, t):
    """The heat of the turning over R. Hydrogen is a mixture of two gases, one part with even J and three with odd J (Chapter 6)."""
    if g != "H2":
        return rotor(t / THETA_R[g])[2]
    heat = 0
    for first, part_of_gas in ((0, 0.25), (1, 0.75)):
        js = range(first, 60, 2)
        e = [j * (j + 1) * THETA_R[g] / t for j in js]
        w = [(2 * j + 1) * exp(-x) for j, x in zip(js, e)]
        mean = sum(a * x for a, x in zip(w, e)) / sum(w)
        heat += part_of_gas * (sum(a * x * x for a, x in zip(w, e)) / sum(w) - mean * mean)
    return heat


@figure("p6-05-what-is-awake", size=(FULL, 3.3), kind="drawing",
        alt="A table with five rows, H2, N2, CO, Cl2 and I2, and three columns, 30, 300 and 3000 kelvin. Each cell has three "
            "fields for flying, turning and shaking. Flying is full in all cells. Turning is empty for H2 at 30 kelvin and full "
            "elsewhere. Shaking is empty for all at 30 kelvin; at 300 kelvin it is empty for H2, N2 and CO, half full for Cl2 "
            "and nearly full for I2; at 3000 kelvin it is about three quarters full for H2 and nearly full for the others.")
def f(c):
    page(c, FULL, 3.3)
    cols = ((1.7, 30), (5.6, 300), (9.5, 3000))
    for x, t in cols:
        words(c, x + 1.8, 7.95, f"{t} K")
        for i, (s, color) in enumerate((("flying", WAY), ("turning", MANY), ("shaking", ENERGY))):
            words(c, x + 0.6 + 1.2 * i, 7.45, s, size=SMALL, color=color)
    for j, g in enumerate(("H2", "N2", "CO", "Cl2", "I2")):
        y = 6.2 - 1.28 * j
        words(c, 0.95, y + 0.4, TEX[g])
        for x, t in cols:
            assert g != "H2" or t != 30 or turning(g, t) < 0.001
            turn = min(1.0, turning(g, t))
            for i, (v, color) in enumerate(((1.0, WAY), (turn, MANY), (shaking(THETA_V[g], t), ENERGY))):
                part(c, x + 1.2 * i + 0.1, y, x + 1.2 * i + 1.1, y + 0.8, v, color, lines=i == 1)
        c.segment((0.4, y - 0.24), (13.1, y - 0.24), color=GREY, width=0.3)
    words(c, 6.7, 0.35, "The full part of a field is the part of its full heat that the motion takes.", size=SMALL, color=GREY)
