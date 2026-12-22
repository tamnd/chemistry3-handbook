"""P1, Chapter 13, fig:gas-tail-table. The share of the meetings above four energies, at 298 and 308 K."""

import math

from _p1_13 import AIR, PUSH, tint
from _p1_13_law import R

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ENERGY = (10, 25, 50, 100)                              # kJ/mol


def lg(E, T):
    """The power of ten of the share above E."""
    return -1000 * E / (R * T) / math.log(10)


GAIN = [10 ** (lg(E, 308.15) - lg(E, 298.15)) for E in ENERGY]
assert [round(g, 1) for g in GAIN] == [1.1, 1.4, 1.9, 3.7]
assert (round(10 ** (lg(50, 298.15) + 9), 2), round(10 ** (lg(50, 308.15) + 9), 2)) == (1.74, 3.35)      # as in P2, Chapter 6
assert round(R * 298.15 * math.log(10) / 1000, 1) == 5.7                                                 # one power of ten


@figure("p1-13-tail-table", size=(FULL, 2.4), kind="graph",
        alt="Pairs of bars on a scale of powers of ten, for the share of the meetings above 10, 25, 50 and 100 kilojoule "
            "per mole at 298 and 308 kelvin. At 10 the share is about one in fifty, at 25 one in 24 000, at 50 two in a "
            "billion, at 100 three in a billion billions. From 298 to 308 kelvin the shares grow by 1.1, 1.4, 1.9 and 3.7.")
def tail_table(c):
    f = ph.Frame(c, (-19, 0), (0, 4), box=(0, 0, 12.5, 5.2))
    for k in range(-18, 1, 3):
        c.segment(f(k, 0), f(k, 4), color="muted", width=0.4)
        c.label((f(k, 0)[0], -0.5), "1" if k == 0 else f"10^{{{k}}}", pos="center")
    c.segment(f(-19, 0), f(0, 0), width=0.9)
    for i, (E, g) in enumerate(zip(ENERGY, GAIN, strict=True)):
        for T, up, colour in ((298.15, 0.68, AIR), (308.15, 0.32, PUSH)):
            y, x = 3 - i + up, lg(E, T)
            c.polygon(list(f.pts([-19, x, x, -19], [y - 0.16, y - 0.16, y + 0.16, y + 0.16])), width=0.6,
                      fill=tint(colour, 0.55 if colour == AIR else 0.35))
        c.text((-0.35, f(0, 3.5 - i)[1]), f"{E} kJ/mol", pos="left")
        c.text((14.0, f(0, 3.5 - i)[1]), f"× {g:.1f}")
    x = f(-15, 0)[0]
    c.text((x + 0.15, f(0, 0.70)[1]), "298 K", pos="right", size="footnotesize", color=AIR)
    c.text((x + 0.15, f(0, 0.30)[1]), "308 K", pos="right", size="footnotesize", color=PUSH)
    c.text((14.0, 5.65), "ten degrees", size="footnotesize")
    c.text((6.2, 5.65), "share of the meetings above this energy", size="footnotesize")
    c.view(-2.9, 15.6, -0.9, 6.0)
