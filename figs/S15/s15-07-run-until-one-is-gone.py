"""S15, Chapter 7, fig:run-until-one-is-gone. The still of the moving figure run-until-one-is-gone: start, half way, end."""

from _s15 import BUILDS, GREY, MARK, STRUT, WATER, page, runs_out
from _s15_07 import MASS, bar

from chb.figlib import FULL, figure

H2 = 4.00 / MASS["H2"]
STATES = (("start", 0.0), ("half way", 0.25), ("end", 0.5))      # moles of O2 that are used
HIGH = 2.0                                                       # cm for 1 mol


@figure("s15-07-run-until-one-is-gone", size=(FULL, 2.4), kind="drawing",
        alt="Three groups of bars for the moles of H2, O2 and H2O. Start: 1.98, 0.50 and 0. Half way: 1.48, 0.25 and 0.50. End: 0.98, 0 and 1.00. At the end the bar of H2 is striped, and the place of the O2 has a dashed border.")
def f(c):
    page(c, FULL, 2.4)
    for k, (name, used) in enumerate(STATES):
        x = 0.3 + 4.45 * k
        c.segment((x, 1.1), (x + 4.0, 1.1), width=1.0)
        for j, (s, n, colour) in enumerate(((r"H$_2$", H2 - 2 * used, BUILDS), (r"O$_2$", 0.5 - used, GREY), (r"H$_2$O", 2 * used, WATER))):
            u = x + 0.7 + 1.3 * j
            if n > 0:
                bar(c, u - 0.42, 1.1, u + 0.42, 1.1 + HIGH * n, colour, k=0.65, dash=k == 2 and j == 0)
            elif k == 2:
                runs_out(c, u - 0.45, 1.15, u + 0.45, 1.95)
            c.text((u, 1.1 + HIGH * n + (0.28 if n > 0 or k < 2 else 0.5)), f"{n:.2f}" if n else "0")
            c.text((u, 0.78), STRUT + s)
        c.text((x + 2.0, 0.28), STRUT + name, color=MARK)
    c.text((0.3, 5.75), "moles", pos="right", gap=0)
