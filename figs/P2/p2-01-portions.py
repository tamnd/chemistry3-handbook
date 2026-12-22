"""P2, Chapter 1, fig:eqp-portions. Two powders as strips of their mass, cut into the portions that make 1 g of gas."""

from _p2_01 import ACID, SODA, molar

from chb.figlib import FULL, figure, tint

GAS = 1.0 / molar("CO2") / 3                                            # mol of the reaction that makes 1 g of gas
CUT = {"NaHCO3": 3 * GAS * molar("NaHCO3"), "C6H8O7": GAS * molar("C6H8O7")}
HEAP = {"NaHCO3": 6.0, "C6H8O7": 5.0}
assert [round(x, 2) for x in CUT.values()] == [1.91, 1.46]
assert [round(HEAP[s] / CUT[s], 2) for s in HEAP] == [3.14, 3.44]

ALT = ("Two strips. The strip of soda is 6.0 g long and is cut into portions of 1.91 g: three whole ones and a small "
       "rest, 3.14 portions. The strip of acid is 5.0 g long and is cut into portions of 1.46 g: three whole ones and a "
       "larger rest, 3.44 portions. The longer strip has fewer portions.")


@figure("p2-01-portions", size=(FULL, 1.75), alt=ALT, kind="graph")
def portions(c):
    k, h, x0 = 1.72, 0.85, 1.5
    for (s, m), name, colour, y in zip(HEAP.items(), ("soda", "acid"), (SODA, ACID), (1.75, 0), strict=True):
        a = 0.0
        n = 0
        while a < m - 1e-9:
            b = min(a + CUT[s], m)
            whole = b - a > CUT[s] - 1e-9
            n += 1
            c.path([(x0 + k * a, y), (x0 + k * b, y), (x0 + k * b, y + h), (x0 + k * a, y + h)], closed=True, color=colour,
                   width=1.0, fill=tint(colour, 0.6 if whole else 0.88))
            if whole:
                c.text((x0 + k * (a + b) / 2, y + h / 2), f"{CUT[s]:.2f} g")
            a = b
        c.text((x0 - 0.2, y + h / 2), name, pos="left", gap=0, color=colour)
        c.text((x0 + k * m + 0.2, y + h / 2), f"{m / CUT[s]:.2f} portions", pos="right", gap=0, color=colour)
    y = -0.45
    c.arrow((x0, y), (x0 + k * 6.6, y), width=0.8)
    for t in range(7):
        c.segment((x0 + k * t, y), (x0 + k * t, y - 0.1), width=0.7)
        c.text((x0 + k * t, y - 0.38), str(t))
    c.text((x0 + k * 6.6, y), "grams", pos="right")
