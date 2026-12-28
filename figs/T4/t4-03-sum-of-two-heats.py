"""T4, Chapter 3, Section 4. The heats of reforming and of burning against the oxygen, and their sum. The still picture of a moving figure."""

from _t4_03 import BURN_METHANE, ENERGY, FULL, GREY, H_REF, MASS, OXYGEN, REFORM, curve, figure, mark, page, plot, says, words

H = 2.9


@figure("t4-03-sum-of-two-heats", size=(FULL, H), kind="graph",
        alt="A graph of heat in kilojoules for one mole of methane against the moles of oxygen from 0 to 1. The heat of reforming begins at plus 206 and falls to plus 103. The heat of burning falls from 0 to minus 401. The sum begins at plus 206, crosses zero at 0.41 moles of oxygen, and ends at minus 298.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 9.4, 6.2), (0, 1), (-450, 250), (0, 0.2, 0.4, 0.6, 0.8, 1), (-400, -200, 0, 200), "oxygen, moles for one mole of methane", "heat into the gas, kJ", grid=True)
    c.segment(at(0, 0), at(1, 0), color=GREY, width=1.0)

    def reform(x):
        return H_REF * (1 - x / 2)

    def burn(x):
        return -BURN_METHANE * x / 2

    curve(c, at, reform, 0, 1, REFORM, width=1.6)
    curve(c, at, burn, 0, 1, ENERGY, width=1.6)
    curve(c, at, lambda x: reform(x) + burn(x), 0, 1, MASS, width=2.4)
    assert abs(reform(OXYGEN) + burn(OXYGEN)) < 1e-9 and [round(f(1)) for f in (reform, burn)] == [103, -401]
    mark(c, *at(OXYGEN, 0), MASS)
    words(c, at(OXYGEN, 0)[0] + 0.1, at(0, 45)[1], "0.41", pos="right", colour=MASS)
    for v, t, colour in ((reform(1), "reforming takes", REFORM), (reform(1) + burn(1), "the sum of both", MASS), (burn(1), "burning gives", ENERGY)):
        words(c, 9.55, at(0, v)[1], t, pos="right", colour=colour)
    says(c, 13.3, 6.8, "computed at 25 °C")
