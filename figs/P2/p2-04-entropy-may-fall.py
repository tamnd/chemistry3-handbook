"""P2, Chapter 4, fig:why-entropy-may-fall. Four changes in which the system loses entropy and the surroundings gain more."""

from _p2_04 import AMMONIA, DH_FUS, FORM, S_MELT, SLAKE, SURR, ZERO_C, around, of

from chb.figlib import FULL, figure, tint

ROWS = (("water freezes at −10 °C", -S_MELT, DH_FUS / (ZERO_C - 10), "−21.99", "+22.83"),
        ("quicklime and water", of("S", *SLAKE), around(SLAKE), "−26.27", "+218.58"),
        ("ammonia forms", of("S", *AMMONIA), around(AMMONIA), "−198.75", "+309.31"),
        ("hydrogen burns to water", of("S", *FORM), around(FORM), "−163.34", "+958.68"))


@figure("p2-04-entropy-may-fall", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four pairs of bars in joules per kelvin. In each pair the bar of the system goes to the left of zero and the bar of the "
            "surroundings goes further to the right: freezing water, quicklime with water, ammonia and burning hydrogen.")
def entropy_may_fall(c):
    c.view(-640, 1110, -0.55, 8.9)
    c.segment((0, 0.1), (0, 8.2), width=0.8)
    for k, (name, system, rest, a, b) in enumerate(ROWS):
        assert (f"{system:+.2f}".replace("-", "−"), f"{rest:+.2f}") == (a, b) and system + rest > 0
        y = 7.8 - 2.1 * k
        for top, v, colour, word in ((y, system, "accent", a), (y - 0.75, rest, SURR, b)):
            c.polygon([(0, top), (v, top), (v, top - 0.7), (0, top - 0.7)], fill=tint(colour, 0.45), color=colour, width=0.8)
            c.text((v, top - 0.35), word, pos="right" if v > 0 else "left", gap=3, color=colour)
        c.text((-630, y - 1.1), name, pos="right", gap=0)
    c.text((-20, 8.55), "system", pos="left", color="accent")
    c.text((20, 8.55), "surroundings", pos="right", color=SURR)
