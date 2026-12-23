"""Q1, Chapter 6, fig:spi-data-lab-bars. The sum of all prices for helium, lithium and beryllium, with a free place beside each bar."""

from _q1_06 import INK, KINETIC, MOST, WALL, bar, frame, page, prices, text

from chb.figlib import figure

H = 2.6
SUM = {n: sum(prices()[n]) for n in ("He", "Li", "Be")}
assert [round(v, 3) for v in SUM.values()] == [79.005, 203.486, 399.149]


@figure("q1-06-data-lab-bars", size=(MOST, H), kind="graph",
        alt="Three red bars for the sums of the measured prices: helium 79, lithium 203 and beryllium 399 electronvolts. Beside each bar stands an empty place with a dotted edge.")
def bars(c):
    page(c, MOST, H)
    f = frame(c, (0, 6), (0, 560), (1.3, 1.0, 11.8, 5.9))
    f.axes("", "", xticks=[], yticks=range(0, 501, 100), grid=True)
    text(c, *f(0, 560), "all electrons, eV", INK, "above right", gap=6)
    for i, (n, v) in enumerate(SUM.items()):
        x = f(1 + 1.9 * i, 0)[0]
        bar(c, x - 0.55, 1.0, 1.0, v * f.ky, KINETIC, 0.45)
        text(c, x - 0.55, 1.0 + v * f.ky, f"{v:.0f}", INK, "above", gap=3)
        c.path([(x + 0.05, 1.0), (x + 1.05, 1.0), (x + 1.05, 5.75), (x + 0.05, 5.75)], closed=True, color=WALL, fill="white", width=0.9, dash="dotted")
        text(c, x + 0.55, 5.3, "yours", WALL)
        text(c, x, 1.0, {"He": "helium", "Li": "lithium", "Be": "beryllium"}[n], INK, "below", gap=4, size="small")
