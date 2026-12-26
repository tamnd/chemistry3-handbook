"""P7, Chapter 8, fig:wal-error-in-strong-base. What the meter shows against the true pH, for two glasses in 0.1 mol/L of sodium."""

import math

from _p7 import GREY, STRUT, page
from _p7_08 import names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SODIUM = 0.1


def shown(ph_true, k):
    return -math.log10(10**-ph_true + k * SODIUM)


assert abs(shown(10, 1e-11) - 10) < 0.01 and abs(shown(14, 1e-11) - 12) < 0.01 and round(shown(13, 1e-12), 2) == 12.7


@figure("p7-08-error-in-strong-base", size=(FULL, 3.1), kind="graph",
        alt="The pH on the meter against the true pH, both from 8 to 14. A thin line shows where both are equal. Both glasses follow it up to 10. The better one "
            "bends off slowly and reaches about 13. The other bends off after 11 and stands still at 12.")
def error(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (8, 14), (8, 14), box=(1.3, 1.3, 7.9, 6.6))
    f.axes("", "", "", "", xticks=(8, 10, 12, 14), yticks=(8, 10, 12, 14), xat=8, over=0.12)
    names(c, f, "true pH", "pH on the meter", down=0.85, up=0.2)
    c.segment(f(8, 8), f(14, 14), color=GREY, width=0.9)
    xs = [8 + 0.03 * k for k in range(201)]
    f.curve((xs, [shown(x, 1e-12) for x in xs]), color="accent", width=2.3)
    f.curve((xs, [shown(x, 1e-11) for x in xs]), color="ink", width=2.3, dash="dashed")
    for y, words in ((14, "no error"), (shown(14, 1e-12), r"$k = 10^{-12}$"), (shown(14, 1e-11), r"$k = 10^{-11}$")):
        c.text(f(14, y), words if words[0] == "$" else STRUT + words, pos="right", gap=5)
    c.text((10.2, 3.2), STRUT + "0.1 mol/L", pos="right", gap=0, color="mutedtext")
    c.text((10.2, 2.75), STRUT + "of sodium, 25 °C", pos="right", gap=0, color="mutedtext")
