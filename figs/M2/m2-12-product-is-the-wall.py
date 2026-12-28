"""The layer of spinel between two oxides after 14 hours and after 56 hours. The moving twin is interactive/product-is-the-wall."""

from _m2_making import *

SCALE = 0.19                                           # cm on paper for one micrometre


@figure("m2-12-product-is-the-wall", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Two pictures of the same place. After 14 hours a layer of 10 micrometres of spinel lies between magnesium oxide and aluminium oxide. After 56 hours, four times as long, the layer is 20 micrometres thick. A dashed line shows the old border: one quarter of the layer lies on its left, three quarters on its right. The arrows of the ions are shorter in the thick layer.")
def wall(c):
    page(c, FULL, 2.45)
    y0, y1 = 1.55, 4.75
    for x, t in ((0.3, clock(10e-6)), (7.0, 4 * clock(10e-6))):
        w = thick(t) * 1e6 * SCALE
        old = x + 2.15
        a, b = old - w / 4, old + 3 * w / 4
        block(c, x, y0, a, y1, MGO)
        block(c, a, y0, b, y1, SPI, 0.72)
        block(c, b, y0, x + 6.1, y1, ALO)
        c.segment((old, y0 - 0.15), (old, y1 + 0.15), color="ink", width=1.2, dash="dashed")
        c.text(((x + a) / 2, 3.2), r"$\mathrm{MgO}$")
        c.text(((b + x + 6.1) / 2, 3.2), r"$\mathrm{Al_2O_3}$")
        words(c, (old + b) / 2, 3.2, "spinel")
        c.segment((a, 1.2), (b, 1.2), color="ink", width=1.4)
        for q in (a, b):
            c.segment((q, 1.08), (q, 1.32), color="ink", width=1.4)
        words(c, (a + b) / 2, 0.8, f"{thick(t) * 1e6:.0f} µm")
        words(c, x + 3.05, 5.6, f"after {t / HOUR:.0f} hours", colour="mutedtext")
        words(c, old + 0.1, 5.12, "old border", "right", "mutedtext")
        long = 1.5 if x < 1 else 0.75
        c.arrow((a + 0.15, 4.2), (a + 0.15 + long, 4.2), color=POS, width=1.7)
        c.arrow((b - 0.15, 2.2), (b - 0.15 - long, 2.2), color=OTHER, width=1.7)
    note(c, 0.3, 0.25, r"model with $D_\mathrm{eff} = 10^{-15}$ m²/s; the longer the arrow, the faster the stream", "right")
