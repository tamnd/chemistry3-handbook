"""P6, Chapter 4, fig:mon-two-roads. The entropy of liquid mercury from below and from above."""

from _p6_04 import ATM, ENERGY, FULL, GREY, SMALL, STORE, WAY, arrow, entropy, page, words

from chb.figlib import figure


@figure("p6-04-two-roads-to-mercury", size=(FULL, 3.4), kind="graph",
        alt="An upright scale of entropy from 0 to 200 joules per kelvin and mole. On the left two arrows go up: heats of the "
            "solid, 60.0, and melting, 10.0, to 69.96. On the right the vapour begins at 190.40, and two arrows go down: "
            "vaporization 94.10 and cooling 27.24, to 69.06. Both roads end at the liquid at minus 38.88 degrees Celsius.")
def f(c):
    page(c, FULL, 3.4)
    y0, k = 0.7, 0.0365
    def at(s):
        return y0 + k * s
    gas = entropy("Hg", 629.73, ATM)
    end = gas - 94.0956 - 27.2412
    assert f"{gas:.2f}" == "190.40" and abs(end - 69.065) < 0.002 and abs(4.184 * (14.34 + 2.38) - 69.956) < 0.001
    c.arrow((1.5, y0), (1.5, at(205)), width=1.1)
    for s in (0, 50, 100, 150, 200):
        c.segment((1.4, at(s)), (1.6, at(s)), width=0.9)
        words(c, 1.3, at(s), str(s), pos="left", size=SMALL)
    words(c, 0.2, 8.4, "entropy / (J/(K mol))", pos="right", size=SMALL)
    def step(x, a, b, color, name, value, low=None):
        c.segment((x - 0.7, at(a)), (x + 0.7, at(a)), color=GREY, width=0.7)
        c.segment((x - 0.7, at(b)), (x + 0.7, at(b)), color=GREY, width=0.7)
        arrow(c, (x, at(a)), (x, at(b)), color=color, width=2.4)
        m = at((a + b) / 2)
        words(c, x + 0.25, m + 0.2, name, pos="right", size=SMALL, color=color)
        words(c, x + 0.25, m - 0.2, value, pos="right", size=SMALL, color=color)
    step(2.9, 0, 60.0, STORE, "heats of the", "solid, 60.0")
    arrow(c, (4.6, at(60.0)), (4.6, at(69.96)), color=ENERGY, width=2.4)
    words(c, 4.85, at(63.5), "melting, 9.96", pos="right", size=SMALL, color=ENERGY)
    c.segment((3.6, at(60)), (4.9, at(60)), color=GREY, width=0.7)
    step(11.0, gas, gas - 94.0956, WAY, "vaporization,", "−94.10")
    step(9.1, gas - 94.0956, end, STORE, "cooling,", "−27.24")
    c.segment((9.1, at(gas - 94.0956)), (11.0, at(gas - 94.0956)), color=GREY, width=0.7)
    words(c, 11.0, at(gas) + 0.3, "vapour at 356.58 °C, 190.40", color=WAY, size=SMALL)
    c.segment((4.0, at(69.96)), (6.6, at(69.96)), width=1.3)
    c.segment((6.6, at(end)), (9.8, at(end)), width=1.3)
    words(c, 6.6, at(69.96) + 0.75, "liquid at −38.88 °C", size=SMALL)
    words(c, 5.6, at(69.96) + 0.3, "69.96")
    words(c, 7.6, at(end) - 0.33, "69.06")
    words(c, 3.6, at(0) - 0.35, "the road up", color=STORE)
    words(c, 10.2, at(0) - 0.35, "the road down", color=WAY)
