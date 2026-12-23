"""P3, Chapter 7, fig:pot-drop-in-the-air. A drop of water in dry air, in full air and in air with too much vapour."""

from _p3 import page
from _p3_07 import GIBBS, MATTER, RT, WATER, log_mu, minus, shelf, tint, words

from chb.figlib import FULL, MARK, figure
from chb.figlib import particles as pt

COLOURS = "real"
CASES = ((0.5, 3, "dry air, 50 \\%", "the drop shrinks"), (1.0, 6, "full air, 100 \\%", "the drop stays"),
         (2.0, 12, "too much vapour, 200 \\%", "the drop grows"))
assert round(log_mu(0.5), 2) == -1.72 == -round(log_mu(2.0), 2)


@figure("p3-07-drop-in-the-air", size=(FULL, 3.2), kind="particles",
        alt="Three boxes of air with a drop of water in each. With 3 molecules of vapour in the air the arrow goes out of the "
            "drop, with 6 two equal arrows go out and in, with 12 the arrow goes into the drop. Below, the level of the "
            "chemical potential in the air: 1.72 kJ/mol under that of the drop, equal, and 1.72 over it.")
def drop(c):
    page(c, FULL, 3.2)
    for k, (h, n, name, what) in enumerate(CASES):
        x = 2.25 + 4.5 * k
        c.rounded_rect(x - 2.0, 3.35, x + 2.0, 7.4, 0.1, color="muted", width=0.8, fill="#F6F8FA")
        y = 5.4
        c.circle((x, y), 0.85, fill=tint(WATER, 0.6), color=WATER, width=1.0)
        words(c, (x, y), "drop")
        ball = [(0.13, 0.0, 0.0)]
        spots = [p for p in pt.scatter([ball] * 40, (x - 1.85, 3.5, x + 1.85, 7.25), seed=3 + k, gap=0.12)]
        far = [p for p in spots if (p[0] - x) ** 2 + (p[1] - y) ** 2 > 1.15 ** 2 and abs(p[1] - y) > 0.35][:n]
        assert len(far) == n
        for p in far:
            pt.molecule(c, (p[0], p[1]), "H2O", r=0.13, turn=p[2] + 67 * k)
        if k != 2:
            c.arrow((x + 0.75, y + (0.13 if k == 1 else 0)), (x + 1.7, y + (0.13 if k == 1 else 0)), color=MATTER, width=2.0, layer=MARK)
        if k == 2:
            c.arrow((x + 1.7, y), (x + 0.75, y), color=MATTER, width=2.0, layer=MARK)
        if k == 1:
            c.arrow((x + 1.7, y - 0.13), (x + 0.75, y - 0.13), color=MATTER, width=2.0, layer=MARK)
        words(c, (x, 3.05), name)
        words(c, (x, 2.62), what, color="mutedtext")
        m = log_mu(h)
        base = 1.35
        shelf(c, x - 1.7, x - 0.35, base, "drop", colour=WATER, side="below")
        shelf(c, x + 0.35, x + 1.7, base + 0.42 * m, "air" + (f", {minus(m, 2)}" if m else ""), colour=GIBBS, side="below")
    assert RT > 0
