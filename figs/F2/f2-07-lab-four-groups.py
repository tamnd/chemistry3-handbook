"""F2, Chapter 7, fig:cry-lab-benzoic. Four invented groups: the mass on the plate and the melting."""

from _f2_07 import PUSH, STEEL, WATER, tint
from _f2_07_clean import PRODUCT
from _f2_07_curves import BENZOIC, at

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PURE, WATER_PER_GRAM = 90, 25                                        # percent of the raw solid; grams for the group A
LOSS = {"A": at(BENZOIC, 20) * WATER_PER_GRAM, "B": 4 * at(BENZOIC, 20) * WATER_PER_GRAM, "C": at(BENZOIC, 0) * WATER_PER_GRAM}
BEST = {k: PURE - v for k, v in LOSS.items()}
assert {k: round(v) for k, v in BEST.items()} == {"A": 83, "B": 61, "C": 86}
PLATE = {"A": 80, "B": 58, "C": 88, "D": 112}                        # invented
assert round(88 - 5 - 0.88 * LOSS["A"] - 0.88 * 3) == 74             # the second round of C, like A
MELTS = {"raw": (110, 117), "A": (121, 122), "B": (121, 122), "C": (115, 119), "D": (104, 118)}      # invented


@figure("f2-07-lab-four-groups", size=(FULL, 2.6), panels=2, kind="graph",
        alt="Left, bars in percent of the raw solid: A 80, B 58, C 88, D 112. A red line marks the most that pure acid can give: 83 for A, 61 for B, 86 for C, so C is over its line. "
            "Right, bars of the melting from first to last: raw 110 to 117, A and B 121 to 122, C 115 to 119, D 104 to 118, and a line at 122 degrees.")
def groups(a, b):
    a.view(-1.5, 10.4, -1.6, 9.4)
    f = ph.Frame(a, (0, 4), (0, 120), box=(0, 0, 9.6, 7.6))
    f.axes("", "", xticks=[], yticks=range(0, 121, 20), grid=True, over=(0.2, 0.2))
    for i, (name, m) in enumerate(PLATE.items()):
        x = i + 0.5
        wet = name == "D"
        a.path([f(x - 0.28, 0), f(x - 0.28, m), f(x + 0.28, m), f(x + 0.28, 0)], closed=True, fill=tint(WATER if wet else PRODUCT, 0.55), color=WATER if wet else PRODUCT, width=0.9)
        if name in BEST:
            a.segment(f(x - 0.42, BEST[name]), f(x + 0.42, BEST[name]), color=PUSH, width=2.0)
        a.text(f(x, 12), f"{m}", gap=0, size="small")
        a.text((f(x, 0)[0], -0.75), name + (", wet" if wet else ""), gap=0)
    a.text((0.1, 8.7), "percent of the raw solid", pos="right", gap=0, size="small")
    b.view(-1.9, 10.4, -1.6, 9.4)
    g = ph.Frame(b, (102, 124), (0, 5), box=(0, 0, 9.6, 7.6))
    g.axes("", "", xticks=range(104, 125, 4), yticks=[], grid=True, over=(0.2, 0.2))
    b.segment(g(122, 0), g(122, 5), color=STEEL, width=1.4, dash="dashed")
    for i, (name, (low, high)) in enumerate(MELTS.items()):
        y = 4.5 - i
        b.path([g(low, y - 0.22), g(high, y - 0.22), g(high, y + 0.22), g(low, y + 0.22)], closed=True, fill=tint(PRODUCT if name != "D" else WATER, 0.45), color=PRODUCT if name != "D" else WATER, width=0.9)
        b.text((-0.3, g(102, y)[1]), name, pos="left", gap=0)
    b.text((0.1, 8.7), "melting, in °C", pos="right", gap=0, size="small")
