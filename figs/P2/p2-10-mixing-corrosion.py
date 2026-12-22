"""P2, Chapter 10, fig:sto-mixing. Two full waters mix, and the mixture can dissolve more calcite."""

import math

from _p2_10 import K1, K2, KH, KSP, KW, MARK, STONE, cave, halves, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl


def held(co2):
    """mg of calcite in a full water that has this much dissolved carbon dioxide, in mmol/L."""
    return cave(co2 / 1000 / KH)["ca"] * 100090


def closed(ca, carbon):
    """The dissolved carbon dioxide and the saturation ratio of a water that exchanges no gas."""
    def minus(ph):
        h = 10 ** -ph
        return carbon * (K1 * h + 2 * K1 * K2) / (h * h + K1 * h + K1 * K2) + KW / h - h - 2 * ca

    h = 10 ** -halves(minus, 3, 12)
    d = h * h + K1 * h + K1 * K2
    return carbon * h * h / d, ca * carbon * K1 * K2 / d / KSP


A, B = cave(0.0010), cave(0.10)
CA = (A["ca"] + B["ca"]) / 2
CARBON = sum(w[k] for w in (A, B) for k in ("co2", "hco3", "co3")) / 2
START, FULLNESS = closed(CA, CARBON)
MORE = halves(lambda m: closed(CA + m, CARBON + m)[1] - 1, 0, 2e-3)
END = closed(CA + MORE, CARBON + MORE)[0]
assert round(CA * 100090) == 182 and round(MORE * 100090) == 37 and round(held(START * 1000)) == 238 and 0.44 < FULLNESS < 0.45


@figure("p2-10-mixing-corrosion", size=(FULL, 3.0), kind="graph",
        alt="Calcite in milligrams for a litre against dissolved carbon dioxide from 0 to 4 millimoles in a litre. The curve of "
            "full water rises fast and then bends. A straight line joins two points on it, 65 and 299 mg. The middle of the "
            "line, 182 mg, is under the curve. An arrow leads from it to the curve at 220 mg.")
def mixing(c):
    f = pl.Frame(c, (0, 4), (0, 350), box=(0, 0, 20, 8.4))
    f.axes("\\text{dissolved carbon dioxide}", "\\text{calcite}", xunit="\\text{mmol/L}", yunit="\\text{mg for a litre}",
           xticks=[0, 1, 2, 3, 4], yticks=[0, 100, 200, 300])
    xs = [4 * (k / 80) ** 2 for k in range(1, 81)]
    line = [f(x, held(x)) for x in xs]
    c.path([f(0, 0), *line, f(4, 0)], closed=True, color=None, fill=tint(STONE, 0.6), layer=BACK)
    c.path([f(0, 0), *line], color=MARK, width=2.0)
    a, b = (f(w["co2"] * 1000, w["ca"] * 100090) for w in (A, B))
    m, e = f(START * 1000, CA * 100090), f(END * 1000, (CA + MORE) * 100090)
    c.segment(a, b, color="ink", width=1.1, dash="dashed")
    c.arrow(m, e, color="#B3372B", width=1.6)
    for p in (a, b, m):
        c.circle(p, 0.19, color="ink", width=0.8, fill="white" if p is m else MARK)
    c.text((a[0] + 0.4, a[1] - 0.35), "thin soil, 65", pos="right", gap=0)
    c.text((b[0], b[1] + 0.75), "forest soil, 299")
    c.text((m[0] + 0.35, m[1] - 0.5), "the mixture, 182", pos="right", gap=0)
    c.text((e[0] - 0.2, e[1] + 0.6), "full again, 220", pos="left", gap=0, color="#B3372B")
    c.text(f(2.7, 60), "hungry water")
    assert math.dist(m, e) > 1
