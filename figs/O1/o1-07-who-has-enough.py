"""O1, Chapter 7, fig:hil-who-has-enough. The share of the tries with at least the energy E, at 25 and at 35 °C."""

import math

from _o1_07 import COLD, R, WARM, ZERO, page

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def share(e, celsius):
    return math.exp(-e / (R * (celsius + ZERO)))


assert f"{share(50, 35) / share(50, 25):.1f}" == "1.9" and f"{share(100, 35) / share(100, 25):.1f}" == "3.7"


@figure("o1-07-who-has-enough", size=(WIDE, 2.6), kind="graph",
        alt="A graph of the share of the tries against the energy from 0 to 120 kilojoule per mole. The axis upwards goes down in steps of a thousand from 1 to ten to the "
            "minus 21. Both lines fall. At 50 the warmer one is 1.9 times as high, at 100 it is 3.7 times as high.")
def tail(c):
    page(c, WIDE, 2.6)
    f = ph.Frame(c, (0, 120), (-21, 0), box=(1.5, 1.05, 10.3, 5.9))
    for p in range(-21, 1, 3):
        c.segment(f(0, p), f(120, p), color="light", width=0.5)
        c.label(f(0, p), "1" if p == 0 else f"10^{{{p}}}", pos="left", gap=3, size="footnotesize", tick=True)
    for e in range(0, 121, 20):
        c.label(f(e, -21), str(e), pos="below", gap=3, size="footnotesize", tick=True)
    c.segment(f(0, -21), f(120, -21), color="ink", width=0.6)
    c.segment(f(0, -21), f(0, 0), color="ink", width=0.6)
    for t, ink in ((25, COLD), (35, WARM)):
        c.path([f(0, 0), f(120, math.log10(share(120, t)))], color=ink, width=1.5)
    for e, words in ((50, "1.9 times"), (100, "3.7 times")):
        a, b = math.log10(share(e, 25)), math.log10(share(e, 35))
        c.segment(f(e, a), f(e, b), color="ink", width=1.4)
        c.text(f(e, b), words, pos="above right", gap=4)
    c.text(f(24, -9), "at 25 °C", pos="left", gap=0, color=COLD)
    c.segment(f(24.5, -9), f(41.5, math.log10(share(41.5, 25)) - 0.1), color=COLD, width=0.5)
    c.text(f(30, -2.2), "at 35 °C", pos="right", gap=0, color=WARM)
    c.segment(f(29.5, -2.4), f(24, math.log10(share(24, 35)) + 0.15), color=WARM, width=0.5)
    c.text((5.9, 0.25), "energy (kJ/mol)", pos="center")
    c.text((0.2, 6.3), "share of the tries", pos="right", gap=0)
