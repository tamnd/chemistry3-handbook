"""B2, Chapter 12: the flashes of a sample whose centres begin one step lower."""

from _b2_12 import OXYGEN, bars, flashes, graph, page

from chb.figlib import FULL, figure

H = 2.2
GAS, _ = flashes(8, start=0)
assert max(range(8), key=lambda k: GAS[k]) == 3 and GAS[7] > GAS[6] and round(GAS[3], 3) == 0.656


@figure("b2-12-check-flashes", size=(FULL, H), aspect="auto", kind="graph",
        alt="Bars for the oxygen of eight flashes. The first three are zero. The tallest is flash 4, and the second top is flash 8.")
def pattern(c):
    page(c, FULL, H)
    f = graph(c, (0.4, 8.6), (0, 0.8), (2.2, 1.2, 12.2, 4.7), tuple(range(1, 9)), (0, 0.2, 0.4, 0.6, 0.8), "number of the flash", "O₂ for one centre",
              yl=("0", "0.2", "0.4", "0.6", "0.8"))
    bars(c, f, GAS, OXYGEN)
