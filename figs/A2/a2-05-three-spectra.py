"""A2, Chapter 5, fig:ifr-three-spectra. Ethanol and octane as films, computed from measured numbers, and between them the measured curve of a ketone."""

from _a2_05 import FULL, WIDTH, Curve, film, page, record, shade, text

from chb.figlib import figure

H = 3.55
ROWS = (("alcohol", film("ethanol", 8)), ("ketone", record("ketone-on-ring-712450")), ("alkane", film("octane", 10)))


@figure("a2-05-three-spectra", size=(FULL, H), kind="spectrum",
        alt="Three infrared curves under one another. The alcohol has a wide valley at the left end. The ketone has a narrow deep valley in the shaded strip in the middle. The alkane has only narrow valleys near 2900 and small ones at the right.")
def three(c):
    page(c, FULL, H)
    for k, (name, data) in enumerate(ROWS):
        y = 6.45 - 2.62 * k
        s = Curve(c, (0.3, WIDTH - 0.3, y, y + 2.4), data, 4000, 600, (4000, 3000, 2000, 1500, 1000) if k == 2 else (), "wavenumber in cm$^{-1}$" if k == 2 else "")
        text(c, s.x(2280), y + 0.75, name, size="small")
    shade(c, s.x(1820), s.x(1650), 1.21, 8.85)
