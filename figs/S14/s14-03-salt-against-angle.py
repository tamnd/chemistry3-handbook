"""S14, Chapter 3, fig:brg-salt-against-angle. The computed peaks of the cube face of rock salt for rays of 110 pm."""

from _s14_03 import SALT, STRUT, bragg, curve, page, ph

from chb.figlib import FULL, figure


@figure("s14-03-salt-against-angle", size=(FULL, 2.6), kind="graph",
        alt="A curve of the current over the angle from 0 to 45 degrees. It lies flat and low, with three thin peaks at 11.2, 23.0 and 35.8 degrees. The first is the highest, and the third is low.")
def salt_against_angle(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 45), (0, 110), box=(0.9, 1.35, 12.7, 6.0))
    f.axes("", "", xticks=range(0, 46, 5), xticklabels=[f"{t}°" for t in range(0, 46, 5)], yticks=(), over=(0.3, 0.2))
    peaks = [(bragg(SALT / 2, n), h) for n, h in ((1, 100), (2, 34), (3, 13))]
    curve(c, f, peaks, wide=0.22)
    for a, h in peaks:
        c.label(f(a + 0.5, h - 2), rf"{a:.1f}°", pos="right", size="large", gap=2)
    c.text((6.8, 0.35), STRUT + "angle between the beam and the layers")
    c.text((1.15, 6.15), STRUT + "current in the chamber", pos="right", gap=0)
