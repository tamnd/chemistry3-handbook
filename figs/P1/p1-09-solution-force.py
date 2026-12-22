"""P1, Chapter 9, fig:bon-solution-force. The slope of the curve of two hydrogen atoms, in six steps and as a smooth line."""

from _p1_09 import MARK, energy_at

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

D = (95.25, 100.54, 105.84, 111.13, 116.42, 121.71, 127.00)
E = (-407.13, -385.56, -362.67, -339.12, -315.41, -291.91, -268.91)
SLOPE = [(b - a) / (q - p) for a, b, p, q in zip(E, E[1:], D, D[1:], strict=False)]
assert [f"{s:.2f}" for s in SLOPE] == ["4.08", "4.32", "4.45", "4.48", "4.44", "4.35"]


def force(d):
    return (energy_at(d + 1) - energy_at(d - 1)) / 2


TOP = max(range(80, 200), key=force)
assert abs(TOP - 114) <= 1 and abs(force(74.14)) < 0.05


@figure("p1-09-solution-force", size=(WIDE, 2.6), kind="graph",
        alt="The force between two hydrogen atoms, as the slope of their energy, against the distance. It is zero at 74 "
            "picometres, rises to 4.48 kilojoules per mole for each picometre at 114, and falls slowly to small "
            "values at 250. Six dots, the steps of the table, lie on the top of the curve.")
def solution_force(c):
    c.aspect = "auto"
    f = ph.Frame(c, (70, 250), (0, 5), box=(0, 0, 7.4, 4.2))
    f.axes("d", r"\text{slope}", r"\text{pm}", r"\text{kJ/mol for each pm}", xticks=(74, 100, 150, 200, 250), yticks=range(6), grid=False)
    top = f(114, 4.48)
    c.path([(top[0], f(114, 0)[1]), top], color="muted", width=0.8, dash="dashed")
    f.curve(force, 74.2, 250, color=MARK, width=1.4)
    for s, p, q in zip(SLOPE, D, D[1:], strict=False):
        c.point(f((p + q) / 2, s), r=2.2, color="ink")
    c.text(f(116, 0.35), "114 pm", pos="right", gap=2)
    c.text(f(140, 4.35), "from here on it tears", pos="right", color=MARK, gap=4)
