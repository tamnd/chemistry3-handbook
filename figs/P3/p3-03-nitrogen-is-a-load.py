"""P3, Chapter 3, fig:tab-nitrogen. The gas that one molecule of methane has to warm, with air and with oxygen."""

from _p3_03 import HEAT, STOCK, H, page, words

from chb.figlib import FULL, figure, particles

COLOURS = "real"
T = 2327


@figure("p3-03-nitrogen-is-a-load", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Two boxes of products. With air: one carbon dioxide, two water and between seven and eight nitrogen molecules, 2327 K. With oxygen: only one carbon dioxide "
            "and two water, 5210 K by the simple account.")
def load(c):
    page(c, FULL, 2.7)
    share = 7.52 * H("N2", T) / 802.3
    assert round(100 * share) == 64
    r = 0.24
    a = particles.box(c, 0.4, 1.6, 7.0, 5.6)
    particles.fill(c, a, {"CO2": 1, "H2O": 2, "N2": 7}, r=r, seed=12)
    b = particles.box(c, 9.1, 1.6, 12.9, 5.6)
    particles.fill(c, b, {"CO2": 1, "H2O": 2}, r=r, seed=5)
    words(c, 3.7, 6.2, "burnt with air", STOCK)
    words(c, 11.0, 6.2, "burnt with oxygen", STOCK)
    words(c, 3.7, 1.05, r"$7.5\ \mathrm{N_2}$ take 64 \% of the heat", "#1D4ED8")
    words(c, 3.7, 0.45, "2327 K", HEAT)
    words(c, 11.0, 1.05, "three molecules share it all", "mutedtext")
    words(c, 11.0, 0.45, "5210 K, if nothing breaks", HEAT)
