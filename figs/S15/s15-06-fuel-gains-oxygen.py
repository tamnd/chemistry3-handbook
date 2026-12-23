"""S15, Chapter 6, fig:lou-fuel-gains-oxygen. One litre of petrol: the masses before and after, as two bars of the same length."""

from _s15 import GREY, WATER, page
from _s15_06 import M, eq

from chb.figlib import FULL, figure, tint

eq("2 C8H18 + 25 O2 -> 16 CO2 + 18 H2O")
n = 750 / M["C8H18"]
KG = [0.750, 12.5 * n * M["O2"] / 1000, 8 * n * M["CO2"] / 1000, 9 * n * M["H2O"] / 1000]
assert [f"{k:.1f}" for k in KG[1:]] == ["2.6", "2.3", "1.1"] and abs(KG[0] + KG[1] - KG[2] - KG[3]) < 1e-6 and f"{KG[0] + KG[1]:.1f}" == "3.4"
RED = "#B91C1C"


@figure("s15-06-fuel-gains-oxygen", size=(FULL, 1.6), kind="graph",
        alt="Two bars of the same length, 3.4 kg. Before: 0.75 kg of petrol and 2.6 kg of oxygen from the air. After: 2.3 kg of carbon dioxide and 1.1 kg of water.")
def f(c):
    page(c, FULL, 1.6)
    k, x0 = 3.0, 1.7
    for y, name, parts in ((2.45, "before", ((KG[0], "petrol", "0.75 kg", "#D4A017"), (KG[1], "oxygen from the air", "2.6 kg", RED))),
                           (0.95, "after", ((KG[2], "carbon dioxide", "2.3 kg", GREY), (KG[3], "water", "1.1 kg", WATER)))):
        c.text((0.8, y + 0.45), name)
        x = x0
        for v, word, kg, colour in parts:
            c.path([(x, y), (x + k * v, y), (x + k * v, y + 0.95), (x, y + 0.95)], closed=True, width=0.8, fill=tint(colour, 0.72))
            c.text((x + k * v / 2, y + 0.69), word)
            c.text((x + k * v / 2, y + 0.27), kg)
            x += k * v
    end = x0 + k * sum(KG[:2])
    for x in (x0, end):
        c.segment((x, 0.3), (x, 3.65), color="muted", width=0.7, dash="dashed")
    c.arrow(((x0 + end) / 2 - 0.9, 0.45), (x0, 0.45), color="muted", width=0.8)
    c.arrow(((x0 + end) / 2 + 0.9, 0.45), (end, 0.45), color="muted", width=0.8)
    c.text(((x0 + end) / 2, 0.45), "3.4 kg both")
