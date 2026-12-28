"""Q2, Chapter 10, fig:irn-lines-to-curve. The six computed lines of formaldehyde, and the curve for two widths."""

from _q2_10 import FULL, HYBRID, SMALL, Strip, curve, lines, page, words

from chb.figlib import figure


@figure("q2-10-lines-to-curve", size=(FULL, 3.2), kind="spectrum",
        alt="Six thin lines at 1198, 1278, 1562, 1852, 2917 and 2968 wavenumbers, their length is the strength. Above them the curve with a width of 10: each "
            "line has a narrow band. Below, the curve with a width of 100: the two lines near 2950 have one band, and the one at 1198 is a foot of its "
            "neighbour.")
def fig(c):
    page(c, FULL, 3.2)
    which = lines("formaldehyde")
    grid = [1000 + 2 * i for i in range(1101)]
    for y, width in ((5.1, 10), (1.3, 100)):
        s = Strip(c, 1.3, 13.2, y, 2.35, left=3200, right=1000)
        points = curve(which, width, grid=grid)
        high = max(v for _, v in points)
        s.top = 1.04 * high
        s.axis(ticks=(3000, 2500, 2000, 1500, 1000), labels=y < 2, name="wavenumber / cm$^{-1}$" if y < 2 else "")
        s.sticks([(w, 0.8 * high * v / 170) for w, v in which], color="#111827", width=1.0, least=0.03)
        s.draw(points, color=HYBRID, width=1.6)
        c.segment((1.3, y), (1.3, y + 2.35), width=0.8)
        t = 400 if width == 10 else 40
        c.segment((1.2, s.y(t)), (1.3, s.y(t)), width=0.8)
        words(c, 1.1, s.y(t), str(t), pos="left", size=SMALL)
        words(c, 8.3, y + 1.7, f"width {width} cm$^{{-1}}$", color=HYBRID)
    words(c, 0.2, 7.85, "molar absorption, L/(mol cm)", pos="right", size=SMALL)
