"""Q2, Chapter 10, fig:irn-gas-liquid. Four bands in the gas and in the liquid, from the tables of Shimanouchi."""

from _q2_10 import EXACT, FULL, GREY, HYBRID, SMALL, Strip, measured, page, tint, words

from chb.figlib import figure

BANDS = (("acetone, CH$_3$ bends", 1364, 1356), ("acetone, C=O", 1731, 1710.5), ("methanol, C-O", 1033, 1030), ("methanol, O-H", 3681, 3328))


@figure("q2-10-gas-against-liquid", size=(FULL, 2.4), kind="spectrum",
        alt="Four rows, each with one band of the gas and the same band of the liquid on a scale from 3800 to 900 wavenumbers. For acetone 1364 and 1356, and "
            "1731 and 1710.5. For the CO bond of methanol 1033 and 1030. The OH band of methanol goes from 3681 to 3328, far to the right.")
def fig(c):
    page(c, FULL, 2.4)
    assert BANDS[3][1] - BANDS[3][2] == 353
    s = Strip(c, 3.9, 13.2, 1.3, 4.4, left=3800, right=900)
    s.axis(ticks=(3500, 3000, 2500, 2000, 1500, 1000))
    for i, (name, gas, liquid) in enumerate(BANDS):
        y = 5.15 - 1.0 * i
        words(c, 3.7, y, name, pos="left")
        c.segment((3.9, y), (13.2, y), color=GREY, width=0.4)
        for w, hue in ((gas, HYBRID), (liquid, EXACT)):
            c.segment((s.x(w), y - 0.28), (s.x(w), y + 0.28), color=hue, width=2.0)
        far = gas - liquid > 100
        words(c, s.x(gas) - 0.12, y + 0.47, f"{gas:g}", pos="left" if not far else "center", color=HYBRID, size=SMALL)
        words(c, s.x(liquid) + 0.12, y + 0.47, f"{liquid:g}", pos="right" if not far else "center", color=EXACT, size=SMALL)
        if far:
            c.path([(s.x(gas) + 0.05, y - 0.12), (s.x(liquid) - 0.05, y - 0.12), (s.x(liquid) - 0.05, y + 0.12), (s.x(gas) + 0.05, y + 0.12)], closed=True,
                   color=None, fill=tint(EXACT, 0.8))
    words(c, 8.0, 5.85, "gas", color=HYBRID)
    words(c, 9.4, 5.85, "liquid", color=EXACT)
