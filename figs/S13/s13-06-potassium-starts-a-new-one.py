"""S13, Chapter 6, fig:tea-potassium-starts-a-new-one. The first price of potassium is as low as that of sodium."""

from _s13 import page
from _s13_06 import PRICES, bars, eV

from chb.figlib import FULL, figure

FIVE = ("Li", "Ne", "Na", "Ar", "K")
E1 = [PRICES[s][0] for s in FIVE]
assert [eV(v) for v in E1] == ["5.39", "21.6", "5.14", "15.8", "4.34"]


@figure("s13-06-potassium-starts-a-new-one", size=(FULL, 2.7), kind="graph",
        alt="Bars for the first price of five elements in electronvolts: Li 5.39, Ne 21.6, Na 5.14, Ar 15.8 and K 4.34. Beside "
            "potassium a dashed bar with a question mark is a little higher than argon: so high would the price be if the new electron "
            "joined the third shell.")
def potassium(c):
    page(c, FULL, 2.7)
    box = (0.8, 1.3, 10.8, 6.1)
    at = bars(c, box, E1, 24, numbers=[eV(v) for v in E1], share=0.6)
    for (x, _), s in zip(at, FIVE, strict=True):
        c.label((x, box[1]), rf"\mathrm{{{s}}}", pos="below", gap=4)
    x, y0 = 11.6, box[1]
    y1 = y0 + (box[3] - y0) * 17 / 24
    c.path([(x - 0.6, y0), (x - 0.6, y1), (x + 0.6, y1), (x + 0.6, y0)], closed=True, color="muted", width=1.0, dash="dashed")
    c.label((x, (y0 + y1) / 2), "?", pos="center", size="large")
    c.label((x, y0), r"\mathrm{K}", pos="below", gap=4)
    c.text((x, 0.45), "if 2, 8, 9")
    c.text((at[4][0], 0.45), "measured")
    c.text((0.8, 6.55), "Price of the first electron (eV)", pos="right", gap=0)
