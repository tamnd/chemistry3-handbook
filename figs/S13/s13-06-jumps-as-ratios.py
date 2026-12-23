"""S13, Chapter 6, fig:tea-jumps-as-ratios. Each price of sodium divided by the one before."""

from _s13 import page
from _s13_06 import PRICES

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NA = PRICES["Na"]
STEP = [b / a for a, b in zip(NA, NA[1:], strict=False)]
assert [f"{s:.1f}" for s in STEP] == ["9.2", "1.5", "1.4", "1.4", "1.2", "1.2", "1.3", "1.1", "4.9", "1.1"]


@figure("s13-06-jumps-as-ratios", size=(FULL, 2.7), kind="graph",
        alt="Each price of sodium divided by the price before it. Two needles stand out: 9.2 from the first to the second electron, "
            "and 4.9 from the ninth to the tenth. All the other steps lie between 1.1 and 1.5. A dashed line at 1 means no change.")
def ratios(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0.3, 10.7), (0, 10), box=(1.0, 1.2, 12.9, 6.1))
    f.axes("", r"\text{Price divided by the one before}", "", "", xticks=range(1, 11), yticks=(0, 1, 5, 10), grid=False,
           xticklabels=[rf"{k}\,\text{{to}}\,{k + 1}" for k in range(1, 11)])
    c.path([f(0.3, 1), f(10.7, 1)], color="muted", width=0.7, dash="dashed")
    for k, s in enumerate(STEP, 1):
        big = s > 2
        c.segment(f(k, 0), f(k, s), color="#7C2D12" if big else "accent", width=4.5 if big else 3)
        c.label(f(k, s), f"{s:.1f}", pos="above", size="footnotesize", gap=2, tick=True)
    c.text((7.0, 0.35), "From which electron to which")
