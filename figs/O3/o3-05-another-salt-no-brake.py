"""O3, Chapter 5, fig:hid-another-salt. Two salts: one brakes, and the other one helps a little."""

from _o3 import OUT, STRUT
from _o3_05 import INKS, dots, graph, left, model, page

from chb.figlib import FULL, figure


@figure("o3-05-another-salt-no-brake", size=(FULL, 2.2), kind="graph",
        alt="First slope against added salt. With salt Z the points rise a little to 1.1. With chloride they fall to about 0.4.")
def views(c):
    page(c, FULL, 2.2)
    f = graph(c, (1.5, 1.3, 9.4, 4.6), (0, 0.050), (0, 1.2), "added salt, mol/L", "first slope, without salt = 1", (0, 0.01, 0.02, 0.03, 0.04, 0.05),
              (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2), ["0", "0.01", "0.02", "0.03", "0.04", "0.05"], ["0", "0.2", "0.4", "0.6", "0.8", "1.0", "1.2"])
    z = lambda x: 1 + 2.2 * x                              # noqa: E731
    cl = lambda x: z(x) * left(x, 0.030)                   # noqa: E731
    f.curve(z, 0, 0.05, color=INKS[1], width=1.4)
    f.curve(cl, 0, 0.05, color=OUT, width=1.4, dash="dashed")
    xs = (0, 0.01, 0.02, 0.03, 0.04, 0.05)
    dots(c, f, xs, [z(x) for x in xs], INKS[1])
    dots(c, f, xs[1:], [cl(x) for x in xs[1:]], OUT, hollow=True)
    c.text((9.7, f(0, z(0.05))[1]), STRUT + "salt Z", pos="right", gap=0, color=INKS[1])
    c.text((9.7, f(0, cl(0.05))[1]), STRUT + "chloride", pos="right", gap=0, color=OUT)
    x = f(0.04, 0)[0]
    c.arrow((x, f(0, z(0.04))[1] - 0.14), (x, f(0, cl(0.04))[1] + 0.14), color="ink", width=0.9, both=True)
    c.text((x - 0.12, f(0, 0.78)[1]), STRUT + "the fair comparison", pos="left", gap=0)
    model(c, 13.3, 0.25)
