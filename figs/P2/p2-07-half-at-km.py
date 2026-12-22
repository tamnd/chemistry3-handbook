"""P2, Chapter 7, fig:cat-half-at-km. The two numbers of an enzyme on its curve, on axes without a unit."""

from _p2_07 import IODIDE, MARK, PEROXIDE, YEAST

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


def f(x):
    return x / (1 + x)


assert f(1) == 0.5 and round(f(9), 6) == 0.9 and round(f(1 / 9), 6) == 0.1


@figure("p2-07-half-at-km", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="The curve of the rate as a part of its highest value, against the concentration of the substrate as a multiple of "
            "K_M. It starts along a straight line, passes one half at 1 K_M, reaches 0.9 at 9 K_M, and comes near the level 1.")
def half_at_km(c):
    pl.plot_frame(c, 0, 10, 0, 1.12, x=r"[\mathrm{S}]/K_\mathrm{M}", y=r"r/r_\mathrm{max}", xticks=(0, 1, 3, 5, 7, 9),
                  yticks=(0, 0.5, 0.9), grid=False)
    c.segment((0, 1), (10, 1), color="muted", width=0.7, dash="dashed")
    c.segment((0, 0), (1.05, 1.05), color=PEROXIDE, width=0.9, dash="dashed")
    c.helper((1, 0), (1, 0.5))
    c.helper((0, 0.5), (1, 0.5))
    c.helper((9, 0), (9, 0.9))
    c.helper((0, 0.9), (9, 0.9))
    c.curve([(i / 20, f(i / 20)) for i in range(201)], color=YEAST)
    c.point((1, 0.5), color=MARK, r=2.2)
    c.point((9, 0.9), color=MARK, r=2.2)
    c.text((1.05, 0.46), "half of the enzymes are busy", pos="right", gap=5, color=MARK)
    c.text((1.15, 1.02), "few molecules: order one", pos="above right", gap=2, color=PEROXIDE)
    c.text((8.7, 0.72), "nearly all are busy: order zero", pos="left", gap=0, color=IODIDE)
