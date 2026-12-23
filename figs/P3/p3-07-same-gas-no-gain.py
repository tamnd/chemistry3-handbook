"""P3, Chapter 7, fig:pot-same-gas-no-gain. Taking a wall away between two different gases and between two equal ones."""

from _p3 import page
from _p3_07 import GIBBS, log_mu, minus, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

COLOURS = "real"
EACH = 7
GAIN = log_mu(0.5)
assert round(GAIN, 2) == -1.72


@figure("p3-07-same-gas-no-gain", size=(FULL, 3.0), kind="particles",
        alt="Two rows of boxes, each box before and after a wall is taken away. Above, seven oxygen molecules on the left and "
            "seven nitrogen molecules on the right, then all mixed: each gas goes from 1 to 0.5 bar and G falls by 1.72 kJ/mol. "
            "Below, nitrogen on both sides: 1 bar before and after, and G does not change.")
def gain(c):
    page(c, FULL, 3.0)
    r, w, h = 0.17, 4.3, 2.35
    pt.key(c, (0.6, 7.2), ["O2", "N2"], r=0.15, step=2.6, words={"O2": "oxygen", "N2": "nitrogen"})
    for k, (left, right) in enumerate((("O2", "N2"), ("N2", "N2"))):
        y = 4.35 - 3.35 * k
        for j in range(2):
            x = 0.3 + 5.5 * j
            c.rounded_rect(x, y, x + w, y + h, 0.06, width=1.2, fill="#F7F9FB")
            bodies = [[(r, -0.7 * r, 0.0), (r, 0.7 * r, 0.0)]] * EACH
            if j == 0:
                c.segment((x + w / 2, y), (x + w / 2, y + h), width=1.8)
                rooms = ((x, x + w / 2, [left] * EACH), (x + w / 2, x + w, [right] * EACH))
            else:
                rooms = ((x, x + w, [left] * EACH + [right] * EACH),)
            for a, b, what in rooms:
                got = pt.scatter(bodies * (len(what) // EACH), (a + 0.08, y + 0.08, b - 0.08, y + h - 0.08), seed=21 + 5 * k + j, gap=0.12)
                order = list(range(len(what)))
                if len(what) > EACH:                           # well stirred: by turns from left to right
                    by_x = sorted(order, key=lambda i: got[i][0])
                    got = [got[i] for i in by_x]
                    what = [(left, right)[i % 2] for i in order]
                for s, p in zip(what, got, strict=True):
                    pt.molecule(c, (p[0], p[1]), s, r=r, turn=p[2])
        c.arrow((4.7, y + h / 2), (5.7, y + h / 2), width=1.1)
        if k:
            c.arrow((5.7, y + h / 2 - 0.3), (4.7, y + h / 2 - 0.3), width=1.1)
        words(c, (0.3 + w / 4, y - 0.3), "1 bar", size="footnotesize")
        words(c, (0.3 + 3 * w / 4, y - 0.3), "1 bar", size="footnotesize")
        words(c, (5.8 + w / 2, y - 0.3), "each gas 0.5 bar" if k == 0 else "1 bar", size="footnotesize")
        words(c, (10.35, y + h / 2 + 0.3), "$\\Delta G$", pos="right", color=GIBBS, gap=0)
        words(c, (10.35, y + h / 2 - 0.2), (f"{minus(GAIN, 2)} kJ/mol" if k == 0 else "0"), pos="right", color=GIBBS, gap=0)
