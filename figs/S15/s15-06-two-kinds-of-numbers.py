"""S15, Chapter 6, fig:lou-two-kinds-of-numbers. The large number counts, the small number builds."""

from _s15 import BUILDS, COUNTS, page
from _s15_06 import eq, fm, mol

from chb.figlib import FULL, figure, tint

eq("2 H2 + O2 -> 2 H2O")


@figure("s15-06-two-kinds-of-numbers", size=(FULL, 1.9), kind="drawing",
        alt="Left 2 H2O in large letters. The large 2 is orange, with the words it counts: two molecules. The small 2 is blue, with the words it builds: two atoms of H in each. "
            "Right two molecules of water, each in an orange ring, and the two atoms of H of one of them are marked in blue.")
def f(c):
    page(c, FULL, 1.9)
    c.label((3.3, 2.4), rf"\textcolor[HTML]{{{COUNTS[1:]}}}{{2}}\;" + fm("H2O", small=True), pos="center", size="Huge", box=(2.6, 0.9))
    c.text((3.0, 4.1), "it counts: two molecules", color=COUNTS)
    c.arrow((2.35, 3.75), (2.35, 3.0), color=COUNTS, width=1.2)
    c.text((3.9, 0.6), "it builds: two atoms of H in each", color=BUILDS)
    c.arrow((3.72, 0.95), (3.72, 1.8), color=BUILDS, width=1.2)
    for k, x in enumerate((8.6, 11.6)):
        c.circle((x, 2.45), 1.25, color=COUNTS, width=1.3, fill=tint(COUNTS, 0.94))
        mol(c, x, 2.45, "H2O", 0.6)
        c.text((x, 4.05), f"molecule {k + 1}", color=COUNTS)
    c.text((10.1, 0.6), "2 atoms of H and 1 of O, two times", color=BUILDS)
