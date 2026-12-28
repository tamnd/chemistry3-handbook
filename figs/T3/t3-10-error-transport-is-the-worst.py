"""T3, Chapter 10, fig:lca-wrong-transport. The parts of the shirt in order, with the lorry marked."""

from _t3 import GREY, MASS, WRONG, page, says, words
from _t3_10 import PARTS, SHIRT, bar

from chb.figlib import figure


@figure("t3-10-error-transport-is-the-worst", size=(5.3, 2.9), kind="graph", aspect="auto",
        alt="Five bars in kilograms of carbon dioxide equivalent: making the cloth 3.35, fifty turns in the dryer 0.66, fifty washes 0.16, landfill 0.07, and 1000 kilometres by lorry 0.015, marked in red and hardly to be seen.")
def fig(c):
    page(c, 5.3, 2.9)
    rows = sorted(zip(SHIRT, PARTS), reverse=True)
    for i, (v, t) in enumerate(rows):
        y, bad = 5.7 - 1.0 * i, "lorry" in t
        words(c, 5.2, y + 0.35, t, pos="left", colour=WRONG if bad else "ink")
        bar(c, 5.4, y, max(v * 1.9, 0.03), 0.7, WRONG if bad else MASS if i == 0 else GREY)
        words(c, 5.52 + v * 1.9, y + 0.35, f"{v:.3f}" if bad else f"{v:.2f}", pos="right", colour=WRONG if bad else "ink")
    c.segment((5.4, 1.5), (5.4, 6.6), width=0.8)
    words(c, 5.4, 6.95, "kg CO$_2$e", pos="right")
    says(c, 13.2, 0.45, "computed for one shirt")
