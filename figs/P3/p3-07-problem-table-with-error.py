"""P3, Chapter 7, fig:pot-problem-table-with-error. The partial volume of alcohol with one wrong row in the table."""

from _p3_07 import ALCOHOL, M_A, M_B, PERCENT, RHO

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
WRONG = 93
assert RHO[WRONG] != 0.80549


def row(p):
    rho = 0.80549 if p == WRONG else RHO[p]
    b, a = PERCENT[p] / M_B, (100 - PERCENT[p]) / M_A
    return b / (a + b), 100 / rho / (a + b)


def pair(p):
    (x0, v0), (x1, v1) = row(p), row(p + 1)
    s = (v1 - v0) / (x1 - x0)
    return (v0 + v1) / 2 + (1 - (x0 + x1) / 2) * s


POINTS = [(p + 0.5, pair(p)) for p in range(88, 98)]
assert [round(v, 1) for q, v in POINTS if q in (92.5, 93.5)] == [60.7, 56.4]
assert all(57.9 < v < 58.5 for q, v in POINTS if q not in (92.5, 93.5))


@figure("p3-07-problem-table-with-error", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Ten points of the partial molar volume of alcohol between 88 and 98 percent by weight. Eight of them lie near 58.2 cubic "
            "centimetres per mole. The point between 92 and 93 percent lies at 60.7 and the one between 93 and 94 at 56.4.")
def spoiled(c):
    ph.plot_frame(c, 88, 98, 55, 62, x=r"\text{alcohol by weight}", xunit=r"\%", y=r"V_\mathrm{B}", yunit="cm³/mol", xticks=[88, 90, 92, 94, 96, 98],
                  yticks=[55, 56, 57, 58, 59, 60, 61, 62])
    c.path(POINTS, color="muted", width=0.8)
    for p in POINTS:
        c.point(p, r=2.6, color=ALCOHOL)
