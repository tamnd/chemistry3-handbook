"""A1, Chapter 6, fig:act-less-eager. The energy of an ion in a crowd below that of the same ion alone in water."""

import math

from _a1_06 import ONE, STRUT, THREE, TWO, W, davies, ion, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RT = 8.314462618 * 298.15 / 1000
DEPTH = [RT * math.log(davies(z, 0.1)) for z in (1, 2, 3)]
assert [f"{d:.2f}" for d in DEPTH] == ["-0.61", "-2.44", "-5.49"] or [f"{d:.1f}" for d in DEPTH] == ["-0.6", "-2.4", "-5.5"]


@figure("a1-06-less-eager", size=(FULL, 2.8), aspect="auto", kind="energy-profile",
        alt="Three hollows below a line for the ion alone in water: 0.6 kJ/mol deep for one charge, 2.4 for two charges and 5.5 for three. At the right the energy of the heat, RT, "
            "2.5 kJ/mol high.")
def hollow(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 10), (-6.5, 1.5), box=(1.5, 0.45, W - 0.3, 6.3))
    f.axes("", "", xticks=(), yticks=range(-6, 2), yticklabels=("$-6$", "", "$-4$", "", "$-2$", "", "0", ""), grid=True, over=(0.0, 0.2), xat=-6.5)
    c.text((1.5, 6.75), STRUT + "energy in kJ/mol", pos="right", gap=0)
    c.path([f(0, 0), f(8.0, 0)], color="ink", width=1.0, dash="dashed")
    c.text(f(2.65, 0), STRUT + "alone in water", pos="above", gap=3)
    for x, z, d, ink in ((1.4, 1, DEPTH[0], ONE), (3.9, 2, DEPTH[1], TWO), (6.4, 3, DEPTH[2], THREE)):
        way = [(x + 0.012 * k, d * (1 + math.cos(math.pi * k / 90)) / 2) for k in range(-90, 91)]
        c.path([f(*q) for q in way], color=ink, width=1.6, closed=False, fill=tint(ink, 0.88))
        a, b = f(x, d)
        ion(c, a, b + 0.34, z, 0.28, width=1.3)
        c.text((a, b), f"$-{abs(d):.1f}$", pos="below", color=ink)
    a, b = f(9.2, 0), f(9.2, -RT)
    c.polygon([(a[0] - 0.35, b[1]), (a[0] + 0.35, b[1]), (a[0] + 0.35, a[1]), (a[0] - 0.35, a[1])], fill="#FDE8D0", color="#9A3412", width=0.9)
    c.text(b, f"{RT:.1f}", pos="below", color="#9A3412")
    c.text(a, STRUT + "heat, $RT$", pos="above", color="#9A3412")
