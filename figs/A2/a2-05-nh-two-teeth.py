"""A2, Chapter 5, fig:ifr-nh-two-teeth. The left end of the curve of an amine with NH2, and an invented tooth of a group with one N-H."""

from _a2_05 import FULL, WIDTH, Curve, invented, page, record, text

from chb.figlib import figure

H = 2.75
DATA = record("amino-ester-468524")


@figure("a2-05-nh-two-teeth", size=(FULL, H), kind="spectrum",
        alt="Above, a measured curve with two narrow valleys near 3471 and 3366, like two teeth, and small ones round 2950. Below, an invented curve with one valley at 3330.")
def teeth(c):
    page(c, FULL, H)
    s = Curve(c, (0.3, WIDTH - 0.3, 4.25, 6.8), DATA, 3700, 2700, floor=0.24)
    for v in (3471, 3366):
        assert abs(s.deepest(v - 20, v + 20) - v) <= 2
        s.under(v, str(v))
    text(c, s.x(2830), 4.75, "with NH$_2$: two teeth", size="small")
    s = Curve(c, (0.3, WIDTH - 0.3, 1.2, 3.75), invented([(3330, 0.5, 45)], 3700, 2700), 3700, 2700, (3600, 3400, 3200, 3000, 2800), "wavenumber in cm$^{-1}$", scale=(0.5, 1.0), floor=0.24)
    s.under(3330, "3330")
    text(c, s.x(2830), 1.7, "with one N-H: one tooth", size="small")
