"""S15, Chapter 7, fig:run-quotients. The moles of N2 and H2, and the moles divided by the large number."""

from _s15 import BUILDS, GREY, MARK, STRUT, page, runs_out
from _s15_07 import MASS, bar

from chb.figlib import FULL, figure

N, H = 28.0 / MASS["N2"], 3.00 / MASS["H2"]
assert f"{N:.3f} {H:.3f} {H / 3:.3f}" == "0.999 1.488 0.496"
HIGH = 2.3                                          # cm for 1 mol


@figure("s15-07-quotients", size=(FULL, 2.4), kind="drawing",
        alt="Left, the moles: N2 0.999 and H2 1.488. Right, the moles divided by the large number: N2 0.999 and H2 0.496. The bar of 0.496 has a dashed border, it runs out first.")
def f(c):
    page(c, FULL, 2.4)
    for x, values, words in ((0.6, (N, H), "moles"), (7.4, (N, H / 3), "moles divided by the large number")):
        c.segment((x, 1.35), (x + 5.4, 1.35), width=1.0)
        for j, (v, s, colour) in enumerate(zip(values, (r"N$_2$", r"H$_2$"), (BUILDS, GREY), strict=True)):
            u = x + 1.5 + 2.4 * j
            bar(c, u - 0.6, 1.35, u + 0.6, 1.35 + HIGH * v, colour, k=0.65)
            c.text((u, 1.6 + HIGH * v), f"{v:.3f}")
            c.text((u, 1.0), STRUT + (s if x < 1 else s + (r" \,$\div$\, 1" if j == 0 else r" \,$\div$\, 3")))
        c.text((x + 2.7, 0.35), STRUT + words, color=MARK)
    c.arrow((6.2, 2.9), (7.2, 2.9), color=MARK, width=1.4)
    runs_out(c, 10.45, 1.25, 12.15, 3.05)
    c.text((11.3, 3.35), STRUT + "runs out first", color=MARK)
