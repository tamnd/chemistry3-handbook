"""O3, Chapter 5, fig:hid-problem-two-salts. Two salts, P and Q."""

from _o3 import STRUT
from _o3_05 import INKS, dots, graph, left, model, page

from chb.figlib import FULL, figure


@figure("o3-05-problem-salt-and-chloride", size=(FULL, 2.15), kind="graph",
        alt="First slope against added salt from 0 to 0.040 mol per litre. With salt P the points rise to 1.12. With salt Q they fall to 0.37.")
def views(c):
    page(c, FULL, 2.15)
    f = graph(c, (1.5, 1.3, 9.6, 4.45), (0, 0.040), (0, 1.2), "added salt, mol/L", "first slope, without salt = 1", (0, 0.01, 0.02, 0.03, 0.04),
              (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2), ["0", "0.010", "0.020", "0.030", "0.040"], ["0", "0.2", "0.4", "0.6", "0.8", "1.0", "1.2"])
    xs = (0, 0.010, 0.020, 0.040)
    p, q = (1.00, 1.03, 1.06, 1.12), (1.00, 0.687, 0.53, 0.373)
    assert all(abs(a * left(x, 1 / 50) - b) < 0.001 for x, a, b in zip(xs, p, q, strict=True))
    f.curve(lambda x: 1 + 3 * x, 0, 0.04, color=INKS[1], width=1.1)
    f.curve(lambda x: (1 + 3 * x) * left(x, 1 / 50), 0, 0.04, color=INKS[3], width=1.1, dash="dashed")
    dots(c, f, xs, p, INKS[1])
    dots(c, f, xs[1:], q[1:], INKS[3], hollow=True)
    c.text((9.85, f(0, 1.12)[1]), STRUT + "salt P: 1.12", pos="right", gap=0, color=INKS[1])
    c.text((9.85, f(0, 0.373)[1]), STRUT + "salt Q: 0.373", pos="right", gap=0, color=INKS[3])
    model(c, 13.3, 0.25)
