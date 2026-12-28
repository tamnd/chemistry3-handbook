import math

from _p8 import EDGE, GREY, STRUT, dot, page
from _p8_curve import KB, kelvin, tension

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

KT = KB * 293.15
hill = lambda x: 4 / 3 * math.pi * (kelvin(20) / math.log(x) * 1e-9) ** 2 * tension(20) / KT  # noqa: E731
assert round(hill(2)) == 182 and 45 < hill(4) < 46 and round(hill(5)) == 34


@figure("p8-02-hill-against-pressure", size=(FULL, 3.1), kind="graph",
        alt="Height of the hill in kT against the relative pressure from 1 to 6. The line falls from above 200 near 1.9 to 182 at 2, "
            "72 at 3, 45 at 4 and 34 at 5. Dashed lines at 23, 46, 92 and 184 kT are marked with the shares 10 to the minus 10, minus 20, "
            "minus 40 and minus 80.")
def against(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (1, 6.2), (0, 215), box=(1.6, 1.35, 11.6, 7.1))
    f.axes("", "", xticks=range(1, 7), yticks=[0, 50, 100, 150, 200])
    lo = 1.0
    hi = 3.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m <= 1 or hill(m) > 215 else (lo, m)
    run = [hi + (6.1 - hi) * k / 200 for k in range(201)]
    f.curve((run, [hill(x) for x in run]), color=EDGE, width=2.6)
    for n in (10, 20, 40, 80):
        y = n * math.log(10)
        c.segment(f(1, y), f(6.2, y), color=GREY, width=0.8, dash="dashed")
        c.text(f(6.2, y), f"$10^{{-{n}}}$", pos="right", gap=4, color=GREY)
    c.text(f(6.2, 215), STRUT + "share", pos="right", gap=4, color=GREY)
    for x, pos in ((2, "above right"), (3, "above right"), (4, "above right"), (5, "")):
        dot(c, f(x, hill(x)), EDGE, 0.1)
        if pos:
            c.text(f(x, hill(x)), f"{hill(x):.0f}" if x != 4 else "45", pos=pos, gap=4)
    c.text(f(5.3, 39.5), "34")
    c.text(f(3.6, 0) - (0, 0.95), STRUT + "relative pressure $x$")
    c.text(f(1, 215) + (0, 0.35), STRUT + "height of the hill, $kT$", pos="right", gap=0)
