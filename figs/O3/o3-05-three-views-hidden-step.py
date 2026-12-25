"""O3, Chapter 5, fig:hid-three-views-hidden-step. A reaction through a hidden pair: the flask, the particles, the law."""

from _o3 import GREY, IN, STRUT, tint
from _o3_05 import UNDER, a_ball, b_ball, bend, model, page, pair, product

from chb.figlib import FULL, figure


@figure("o3-05-three-views-hidden-step", size=(FULL, 2.35), kind="three-views",
        alt="Three pictures side by side. A flask with a clear liquid and a small table of two runs. Free molecules A and B with a pair and a product, joined by arrows. The rate law with a fraction.")
def views(c):
    page(c, FULL, 2.35)
    for k, t in enumerate(("what you see", "what the particles do", "what the symbols say")):
        x0 = (0.2, 4.35, 9.0)[k]
        x1 = (4.15, 8.8, 13.26)[k]
        c.rounded_rect(x0, 0.4, x1, 5.05, 0.12, color=GREY, width=0.8)
        c.text(((x0 + x1) / 2, 5.4), STRUT + t)
    # the flask, and two runs
    c.path([(1.75, 4.7), (1.75, 4.1), (0.95, 2.75), (0.95, 2.55), (3.35, 2.55), (3.35, 2.75), (2.55, 4.1), (2.55, 4.7)], color="ink", width=1.1)
    c.path([(1.36, 3.44), (0.95, 2.75), (0.95, 2.55), (3.35, 2.55), (3.35, 2.75), (2.94, 3.44)], closed=True, color=None, fill=tint(IN, 0.88), layer=UNDER)
    c.segment((1.36, 3.44), (2.94, 3.44), color=IN, width=0.9)
    c.text((1.45, 2.1), STRUT + "B, mol/L", size="footnotesize")
    c.text((3.15, 2.1), STRUT + r"$k_\mathrm{obs}$, $\mathrm{s^{-1}}$", size="footnotesize")
    c.segment((0.5, 1.83), (3.85, 1.83), color=GREY, width=0.7)
    for y, b in ((1.5, 0.010), (1.1, 0.10), (0.7, 1.0)):
        c.text((1.45, y), {0.010: "0.010", 0.10: "0.10", 1.0: "1.0"}[b], size="footnotesize")
        c.text((3.15, y), f"{bend(b):.2g}" if b < 1 else f"{bend(b):.1f}", size="footnotesize")
    assert [f"{bend(b):.2g}" for b in (0.010, 0.10, 1.0)] == ["0.33", "1.3", "1.9"]
    # the particles
    a_ball(c, 5.55, 4.45, 0.2)
    c.text((5.55, 4.0), STRUT + "A", size="footnotesize")
    b_ball(c, 7.6, 4.45, 0.2)
    c.text((7.6, 4.0), STRUT + "B", size="footnotesize")
    c.arrow((6.38, 3.95), (6.38, 3.1), color="ink", width=1.0)
    c.arrow((6.78, 3.1), (6.78, 3.95), color="ink", width=1.0)
    c.text((7.0, 3.52), STRUT + "often", pos="right", gap=0, size="footnotesize", color="mutedtext")
    pair(c, 6.58, 2.7, 0.2)
    c.text((7.15, 2.7), STRUT + "pair", pos="right", gap=0, size="footnotesize")
    c.arrow((6.58, 2.35), (6.58, 1.45), color="ink", width=1.0)
    c.text((6.8, 1.9), STRUT + "seldom", pos="right", gap=0, size="footnotesize", color="mutedtext")
    product(c, 6.58, 1.1, 0.2)
    c.text((7.15, 1.1), STRUT + "P", pos="right", gap=0, size="footnotesize")
    # the symbols
    c.text((11.13, 4.35), r"$\mathrm{A + B \rightleftharpoons AB \longrightarrow P}$")
    c.text((11.13, 3.05), r"$\displaystyle k_\mathrm{obs} = \frac{kK[\mathrm{B}]}{1 + K[\mathrm{B}]}$")
    c.text((11.13, 1.7), STRUT + r"$K$ = 20 L/mol")
    c.text((11.13, 1.15), STRUT + r"$k$ = 2.0 $\mathrm{s^{-1}}$")
    model(c, 13.26, 0.12)
