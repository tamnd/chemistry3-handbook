"""S13, Chapter 9, fig:mos-problem-judge-lines. Three graphs from the same ten measurements: the wavelength against the place, the root
against the count of the metals on the plate, and the root against the place in the order of the mass."""

from _s13_09 import MASS, STRONG, SYMBOL, TEAL, TEN, root

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ORDER = sorted(TEN, key=lambda z: MASS[SYMBOL[z]])
SEAT = dict(zip(ORDER, TEN, strict=True))


@figure("s13-09-problem-judge-lines", size=(FULL, 2.3), panels=3, share=False, aspect="auto", kind="graph",
        alt="Three graphs with ten points each. In A the wavelength falls along a curve from the place 20 to 30. In B the root is drawn against the numbers 1 to 10, and between the first and the second point the step is twice as large. In C the root is drawn against the place, and at 27 one point is too high and at 28 one is too low.")
def three(a, b, d):
    ph.plot_frame(a, 19, 31, 0.1, 0.36, "Z", r"\text{wavelength (nm)}", xticks=(20, 25, 30), yticks=(0.1, 0.2, 0.3))
    ph.plot_frame(b, 0, 11, 0.85, 1.5, r"\text{metal}", r"\sqrt{f}", xticks=(1, 5, 10), yticks=(0.9, 1.1, 1.3, 1.5))
    ph.plot_frame(d, 19, 31, 0.85, 1.5, "Z", r"\sqrt{f}", xticks=(20, 25, 30), yticks=(0.9, 1.1, 1.3, 1.5))
    for k, z in enumerate(TEN):
        a.point((z, STRONG[z]), color=TEAL, r=2.0)
        b.point((k + 1, root(STRONG[z])), color=TEAL, r=2.0)
        d.point((SEAT[z], root(STRONG[z])), color=TEAL, r=2.0)
    for c, words in ((a, "student A"), (b, "student B"), (d, "student C")):
        c.caption = words
