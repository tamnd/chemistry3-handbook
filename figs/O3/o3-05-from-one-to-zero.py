"""O3, Chapter 5, fig:hid-from-one-to-zero. The bend with its two straight ends, which cross at the half point."""

from _o3 import GREY, STRUT
from _o3_05 import K, TOP, bend, dots, graph, model, page

from chb.figlib import FULL, figure


@figure("o3-05-from-one-to-zero", size=(FULL, 2.35), kind="graph",
        alt="A curve of the rate constant against the concentration of B. It rises, bends and comes near a ceiling at 2.0 per second. Two thin lines, one through zero and one level, cross at 0.050 mol per litre.")
def views(c):
    page(c, FULL, 2.35)
    f = graph(c, (1.4, 1.35, 9.6, 4.9), (0, 0.40), (0, 2.4), r"$[\mathrm{B}]$, mol/L", r"$k_\mathrm{obs}$, $\mathrm{s^{-1}}$",
              (0, 0.1, 0.2, 0.3, 0.4), (0, 0.5, 1.0, 1.5, 2.0), ["0", "0.1", "0.2", "0.3", "0.4"], ["0", "0.5", "1.0", "1.5", "2.0"])
    f.curve(([0, 0.057], [0, 0.057 * K * TOP]), color=GREY, width=0.9, dash="dashed")
    f.curve(([0, 0.40], [TOP, TOP]), color=GREY, width=0.9, dash="dashed")
    f.curve(bend, 0, 0.40, color="ink", width=1.6)
    bs = (0.01, 0.025, 0.05, 0.1, 0.2, 0.4)
    dots(c, f, bs, [bend(b) for b in bs], hollow=True)
    c.segment(tuple(f(0.05, 0)), tuple(f(0.05, TOP)), color=GREY, width=0.7, dash="dotted")
    c.text((9.85, f(0, TOP)[1]), STRUT + r"ceiling $k$ = 2.0 $\mathrm{s^{-1}}$", pos="right", gap=0)
    c.text((9.85, f(0, 1.3)[1]), STRUT + "order in B near 0", pos="right", gap=0, color="mutedtext")
    c.text(tuple(f(0.065, 0.62)), STRUT + r"half point $1/K$ = 0.050 mol/L", pos="right")
    c.text(tuple(f(0.065, 0.24)), STRUT + "on the left the order is near 1", pos="right", color="mutedtext")
    model(c, 13.3, 0.25)
