"""P7, Chapter 7, fig:btv-same-gas-other-metal. Three exchange currents, one slope."""

from _p7 import OXIDIZED, REDUCED, STRUT, page
from _p7_07 import TAFEL, minor, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

METALS = ((0, "accent", "solid", "1"), (-3, OXIDIZED, "dash dot", "0.001"), (-6, REDUCED, "dashed", "0.000001"))
assert round(3 * TAFEL) == 355


@figure("p7-07-same-gas-other-metal", size=(FULL, 3.1), kind="graph",
        alt="The size of the overpotential from 0 to 1000 millivolts against the current density on an axis with powers of ten. Three parallel lines start "
            "at zero at exchange currents of one millionth, one thousandth and 1 milliampere for each square centimetre. A vertical dotted "
            "line at 10 milliamperes meets them at 118, 473 and 828 millivolts. A horizontal dotted line at 300 millivolts meets them at "
            "currents that are each a thousand times apart.")
def metals(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (-6, 3), (0, 1100), box=(1.6, 1.3, 12.7, 6.6))
    f.axes("", "", "", "", xticks=range(-6, 4), xticklabels=[f"10^{{{k}}}" if k else "1" for k in range(-6, 4)],
           yticks=(0, 200, 400, 600, 800, 1000), over=0.15)
    names(c, f, r"size of the current density $|j|$, mA/cm²", r"$|\eta|$, mV", down=0.95, up=0.2)
    c.segment(f(1, 0), f(1, 1100), dash="dotted", width=1.1)
    c.segment(f(-6, 300), f(3, 300), dash="dotted", width=1.1)
    for lg, ink, dash, _ in METALS:
        c.segment(f(lg, 0), f(3, (3 - lg) * TAFEL), color=ink, dash=dash, width=1.6)
        c.circle(f(1, (1 - lg) * TAFEL), 0.08, color=ink, fill=ink, width=0.4)
        c.circle(f(lg + 300 / TAFEL, 300), 0.08, color=ink, fill=ink, width=0.4)
        c.text(f(1, (1 - lg) * TAFEL) + (-0.1, 0.1), STRUT + f"{(1 - lg) * TAFEL:.0f} mV", pos="above left", color=ink, gap=0)
    c.text(f(1, 1100), STRUT + "one current", pos="above", gap=1)
    c.text(f(-5.9, 300), STRUT + "one push", pos="above right", gap=1)
