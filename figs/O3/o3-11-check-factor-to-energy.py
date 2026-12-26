"""O3, Chapter 11, fig:ipr-check-factor-to-energy. The energy that belongs to a factor in the rate, at 25 °C."""

from _o3_11 import GREY, INKS, RT, graph, lg, math, page
from chb.figlib import FULL, figure


@figure("o3-11-check-factor-to-energy", size=(FULL, 2.35), kind="graph",
        alt="A straight line through zero. The axis below has the factors 1, 10, 100, 1000 and 10 000 at equal distances, the axis on the left has 0 to 25 kilojoules per mole.")
def views(c):
    page(c, FULL, 2.35)
    f = graph(c, (1.6, 1.35, 11.4, 4.85), (0, 4), (0, 25), "the rate gets faster by this factor", "the pass is lower by, in kJ/mol", range(5), (0, 5, 10, 15, 20, 25),
              ["1", "10", "100", "1000", "10 000"])
    for k in range(4):
        for n in range(2, 10):
            q = f(k + lg(n), 0)
            c.segment((q[0], q[1]), (q[0], q[1] + (0.16 if n == 5 else 0.09)), color=GREY, width=0.6)
    f.curve(lambda x: RT * math.log(10) * x, 0, 4, color=INKS[0], width=1.6)
