"""A2, Chapter 9, fig:exh-three-amines. The molecular ions of three amines after a bath in heavy water."""

from _a2_09 import FULL, GREY, MASS, STRUT, Sheet, figure, page, tag

IONS = (74, 73, 75)


@figure("a2-09-problem-three-amines", size=(FULL, 2.1), aspect="auto", kind="spectrum",
        alt="Three small mass spectra from 71 to 77 with one bar each. In spectrum 1 it stands at 74, in spectrum 2 at 73 and in spectrum 3 at 75. A thin dashed line marks 73 in each.")
def amines(c):
    page(c, FULL, 2.1)
    for k, m in enumerate(IONS):
        x0 = 0.25 + 4.5 * k
        s = Sheet(c, (x0, x0 + 3.95, 1.15, 4.1), 71, 77, "mass", range(72, 77), "$m/z$", mark=False)
        c.segment((s.x(73), s.y(0)), (s.x(73), s.y(0.95)), color=GREY, width=0.8, dash="dashed")
        s.bar(m, 0.72, colour=MASS, width=3.2)
        s.name(m, 0.72, str(m), dx=0.0 if m != 73 else 0.35)
        tag(c, x0 + 0.35, 4.2, str(k + 1))
    c.text((6.73, 5.0), STRUT + "dashed: 73, before the bath", color="mutedtext")
