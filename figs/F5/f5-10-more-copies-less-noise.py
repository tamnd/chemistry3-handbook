"""F5, Chapter 10: the share that is left for 30, 300 and 30,000 copies."""

import math

from _f5_10 import CHOSEN, FINE, LN2, MINUTE, STRUT, Dice, Frame, page, steps

from chb.figlib import FULL, figure


@figure("f5-10-more-copies-less-noise", size=(FULL, 2.3), kind="graph",
        alt="Three graphs of the share that is left over one hour. With 30 copies the stairs are high and leave the smooth curve. With 300 copies they "
            "are low and keep close to it. With 30,000 copies no stairs can be seen, and the line covers the curve.")
def noise(c):
    page(c, FULL, 2.3)
    for i, (n, name) in enumerate(((30, "30 copies"), (300, "300 copies"), (30000, "30,000 copies"))):
        x0 = 0.95 + 4.3 * i
        f = Frame(c, (x0, 1.0, x0 + 3.6, 4.75), (0, 60), (0, 1.03), (0, 20, 40, 60), (0, 0.5, 1), ynames=("0", "0.5", "1") if i == 0 else ("", "", ""),
                  xlabel="minutes" if i == 0 else "")
        run = [x / n for x in steps(n, 60, MINUTE, Dice(10))]
        if n > 1000:
            assert max(abs(x - math.exp(-LN2 * t / 10)) for t, x in enumerate(run)) < 0.01
        f.function(lambda t: math.exp(-LN2 * t / 10), 0, 60, color="muted", width=2.6)
        f.stairs(run, color=CHOSEN, width=1.1)
        c.text((x0 + 2.3, 4.35), STRUT + name)
        if i == 0:
            c.text((x0 + 0.05, 5.1), STRUT + "share left", size=FINE, pos="right", gap=0)
        if i == 1:
            c.text((x0 + 2.35, 3.6), STRUT + "grey: the law", size=FINE, color="muted")
            c.text((x0 + 2.35, 3.15), STRUT + "blue: one run", size=FINE, color=CHOSEN)
