"""F2, Chapter 8, fig:dis-each-portion. The grams that each portion of 30 mL brings: 5.00 g at the start, K = 3, 100 mL of water."""

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

GAIN, m = [], 5.00
for _ in range(6):
    new = m / 1.9
    GAIN.append(m - new)
    m = new
assert [f"{g:.2f}" for g in GAIN] == ["2.37", "1.25", "0.66", "0.35", "0.18", "0.10"]


@figure("f2-08-each-portion", size=(WIDE, 2.1), kind="graph",
        alt="Six bars that get shorter: 2.37, 1.25, 0.66, 0.35, 0.18 and 0.10 grams for the first to the sixth portion.")
def bars(c):
    f = ph.Frame(c, (0.3, 6.9), (0, 2.8), box=(0, 0, 8.4, 3.4))
    f.axes("", "", "", "", xticks=range(1, 7), yticks=(0, 1, 2), xticklabels=[str(i) for i in range(1, 7)], yticklabels=("0", "1", "2"))
    c.text(f(0.3, 2.8) + (0.2, 0.2), "brought over, g", pos="right")
    c.text(f(6.9, 0) + (0, -0.75), "portion", pos="left")
    for i, g in enumerate(GAIN, 1):
        a, b = f(i - 0.3, 0), f(i + 0.3, g)
        c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, fill="series1", color="series1", width=0.4)
        c.text(f(i, g), f"{g:.2f}", pos="above", size="footnotesize")
