"""O3, Chapter 11, fig:ipr-more-than-permittivity. Y against the permittivity for four liquids."""

from _o3_11 import GREY, LIQUIDS, OUT, POINT, STRUT, dots, graph, page, words
from chb.figlib import FULL, figure


@figure("o3-11-more-than-permittivity", size=(FULL, 2.55), kind="graph",
        alt="Four points. Ethanol, methanol and water lie on a rising dashed line. Acetic acid is far to the left, at a permittivity of 6.25, and stands higher than ethanol.")
def views(c):
    page(c, FULL, 2.55)
    f = graph(c, (1.5, 1.35, 11.8, 5.4), (0, 90), (-3, 4), "relative permittivity at 25 °C", "ionising power $Y$", range(0, 91, 20), range(-2, 5, 2))
    three = [LIQUIDS[n] for n in ("ethanol", "methanol", "water")]
    f.curve(([x for x, _ in three], [y for _, y in three]), color=GREY, width=1.0, dash="dashed")
    for name, (x, y) in LIQUIDS.items():
        odd = name == "acetic acid"
        dots(c, f, [x], [y], OUT if odd else POINT)
        q = f(x, y)
        if name == "water":
            c.text((q[0] - 0.2, q[1] + 0.12), STRUT + name, pos="left", gap=0)
        else:
            words(c, q[0] + (0.18 if not odd else -0.3), q[1] + (-0.28 if not odd else 0.36), name, OUT if odd else "ink")
