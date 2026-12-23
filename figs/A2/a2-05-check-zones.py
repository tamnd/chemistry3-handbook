"""A2, Chapter 5, fig:ifr-check-zones. Propan-2-ol, ethanenitrile and ethenylbenzene as films, computed from measured numbers. The names stand only here."""

from _a2_05 import FULL, WIDTH, Curve, film, page, text

from chb.figlib import figure

H = 3.55
ROWS = (("1", film("propan_2_ol", 8)), ("2", film("acetonitrile", 25)), ("3", film("styrene", 15)))


@figure("a2-05-check-zones", size=(FULL, H), kind="spectrum",
        alt="Three infrared curves with the numbers 1 to 3. The first has a wide valley near 3350 and many valleys at the right. The second has one narrow valley near 2250. The third has narrow valleys above 3000, at 1630 and 1500, and two deep ones near 900 and 700.")
def zones(c):
    page(c, FULL, H)
    for k, (name, data) in enumerate(ROWS):
        y = 6.45 - 2.62 * k
        s = Curve(c, (0.3, WIDTH - 0.3, y, y + 2.4), data, 4000, 600, (4000, 3000, 2000, 1500, 1000) if k == 2 else (), "wavenumber in cm$^{-1}$" if k == 2 else "")
        text(c, s.x(3900), y + 0.6, name, size="normalsize")
