"""Q1, Chapter 8, fig:hli-potential-of-a-cloud. The energy of a second electron in a cloud with zeta = 2, and near a point charge."""

from _q1_08 import GREY, INK, MOST, PUSH, frame, page, potential, text

from chb.figlib import figure

H = 2.7


@figure("q1-08-potential-of-a-cloud", size=(MOST, H), kind="graph",
        alt="The energy in hartree against the distance from the nucleus from 0 to 3 bohr. The dashed curve of a point charge rises without a limit near zero. The full curve of the cloud meets it from about 1.5 bohr on, and near the nucleus it bends over and ends flat at 2 hartree.")
def cloud_potential(c):
    page(c, MOST, H)
    f = frame(c, (0, 3), (0, 4), (1.15, 1.05, 10.4, 6.15))
    f.axes("r", "V", "bohr", r"\mathit{E}_\mathrm{h}", xticks=(0, 1, 2, 3), yticks=(0, 1, 2, 3, 4), over=0.3)
    f.curve(lambda r: 1 / r, 0.25, 3, color=GREY, width=1.4, dash="dashed")
    f.curve(lambda r: 2 * potential(2 * r), 0, 3, color=PUSH, width=2.0)
    text(c, *f(0.45, 3.1), "point charge in the middle", GREY, "right", gap=0)
    text(c, *f(0.95, 1.5), "cloud", PUSH, "right", gap=0)
    c.point(f(0, 2), r=2.2, color=INK)
    c.segment(f(0.83, 1.4), f(0.72, 1.22), color=PUSH, width=0.5)
