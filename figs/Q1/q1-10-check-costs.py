"""Q1, Chapter 10, fig:ion-check-costs. The exact kinetic energy against the distance, with four distances."""

from _q1_10 import GREY, KINETIC, NARROW, curve, exact, figure, frame, level_axis, line, page, text, upright

H = 2.7
EK = curve(1)
assert [round(exact(R)[1] - 0.5, 1) > 0 for R in (1.0, 2.0, 3.5, 6.0)] == [True, True, False, False] and exact(3.5)[1] < 0.5 and exact(6.0)[1] < 0.5


@figure("q1-10-check-costs", size=(NARROW, H), kind="graph",
        alt="The kinetic energy falls steeply from the left, crosses a dashed line at 0.5 hartree between 2 and 3 bohr, is lowest near 4.5 bohr and rises slowly to the line. Four points: A at 1 bohr and B at 2 bohr above the line, C at 3.5 and D at 6 bohr below it.")
def points(c):
    page(c, NARROW, H)
    f = frame(c, (0.8, 9), (0.3, 1.1), (1.5, 1.0, 12.1, 5.9))
    upright(c, f, (0.4, 0.6, 0.8, 1.0), name=r"E_\mathrm{k}", over=0.3)
    level_axis(c, f, range(1, 9))
    c.segment(f(0.8, 0.5), f(9, 0.5), color=GREY, width=1.0, dash="dashed")
    text(c, *f(8.9, 0.5), "free atom, 0.5", GREY, "above left", gap=3)
    line(c, f, EK, 0.8, 9, KINETIC, 2.0, n=200)
    for name, R in (("A", 1.0), ("B", 2.0), ("C", 3.5), ("D", 6.0)):
        c.point(f(R, exact(R)[1]), color=KINETIC, r=3)
        text(c, *f(R, exact(R)[1]), name, pos="above right" if R < 3 else "below", gap=4, size="small")
