"""P6, Chapter 7, fig:keq-hi-parts. The parts of the constant of hydrogen iodide as steps on a line of factors."""

from _p6_07 import ENERGY, FULL, GREY, HI_FLOOR, HI_MASSES, MANY, MARK, MEASURED, R, SMALL, STORE, WAY
from _p6_07 import arrow, exp, k_hi, page, scale, turns, vib, words

from chb.figlib import figure

T = 700.15
STEPS = (("mass", HI_MASSES, "180.9", WAY), ("HI, twice", (turns("HI", T) * vib("HI", T)) ** 2, r"$76.5^2$", MANY),
         ("H$_2$", 1 / (turns("H2", T) * vib("H2", T)), "1/4.10", STORE), ("I$_2$", 1 / (turns("I2", T) * vib("I2", T)), "1/18,380", STORE),
         ("floor", exp(-HI_FLOOR / (R * T)), "4.06", ENERGY))
assert [round(v, 2 if v < 10 else 0) for v in (76.5**2 / STEPS[1][1], 1 / STEPS[2][1], 1 / STEPS[3][1] / 18380, STEPS[4][1])] == [1.0, 4.1, 1.0, 4.06]


@figure("p6-07-hi-in-parts", size=(FULL, 2.75), kind="graph",
        alt="A line of factors from 1 to ten million. Arrows one under the other: mass up to 181, the two HI up to one million, H2 down to 260,000, "
            "I2 down to 14, floor up to 57. A dot marks the measured value 52.9.")
def f(c):
    page(c, FULL, 2.75)
    at = scale(c, 3.7, 12.7, 1.05, 0, 7, [10**i for i in range(8)], ["1"] + ["10"] + [f"$10^{i}$" for i in range(2, 8)])
    now, y = 1.0, 6.2
    for i, (name, v, factor, color) in enumerate(STEPS):
        new = now * v
        words(c, 0.3, y, name, pos="right", color=color)
        words(c, 3.4, y, f"× {factor}", pos="left", color=color, size=SMALL)
        c.segment((at(now), y - 0.17), (at(now), y + 0.17), color=color, width=1.2)
        arrow(c, (at(now), y), (at(new), y), color=color, width=1.8)
        c.segment((at(new), y), (at(new), y - 0.95 if i < 4 else 1.05), color=GREY, width=0.6, dash="dashed")
        now, y = new, y - 0.95
    assert abs(now / k_hi(T, 0) - 1) < 1e-9 and round(now) == 57
    c.circle((at(52.9), 1.05), 0.09, color=MEASURED, fill=MEASURED, width=0.5, layer=MARK)
    words(c, at(now) + 0.2, 1.5, "$K = 57$, measured 52.9", pos="right", size=SMALL)
    words(c, 8.2, 0.2, "equal steps on this line are equal factors", size=SMALL, color=GREY)
