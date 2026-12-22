"""F3, Chapter 13, fig:con-problem-many-balls. What one more ball is worth when a part of the doubt is shared."""

from _f3_13 import DOUBT, READ
from _f3_13d import MANY

from chb.figlib import BACK, FULL, figure


@figure("f3-13-problem-many-balls", size=(FULL, 2.2), kind="graph",
        alt="Twenty points, the uncertainty of the mean against the number of balls. It falls from 13.9 for one ball to 12.4 for two and 11.0 for ten, and then "
            "hardly any more. A second row shows what would happen without a shared part: 9.8 for two balls and 4.4 for ten.")
def problem_many_balls(c):
    def y(v):
        return 0.3 * v

    c.segment((1.3, 0), (13.2, 0), width=0.8)
    c.segment((1.3, 0), (1.3, y(15)), width=0.8)
    for v in (0, 5, 10, 15):
        c.segment((1.3, y(v)), (13.2, y(v)), color="light", width=0.4, layer=BACK)
        c.label((1.2, y(v)), str(v), pos="left", size="footnotesize", tick=True)
    for n, u in MANY.items():
        x = 1.3 + 0.58 * n
        c.point((x, y(u)), color=READ, r=2.6)
        c.point((x, y(MANY[1] / n ** 0.5)), color=DOUBT, r=1.9)
        if n in (1, 5, 10, 15, 20):
            c.label((x, 0), str(n), pos="below", size="footnotesize", tick=True)
    c.text((13.2, y(11) + 0.42), "with a shared part", pos="left", gap=0, color=READ)
    c.text((13.2, y(5.9)), "if nothing were shared", pos="left", gap=0, color=DOUBT)
    c.text((1.3, y(15) + 0.35), "uncertainty of the mean, parts in a thousand million", pos="right", gap=0)
    c.text((7.2, -0.75), "number of balls", pos="center")
