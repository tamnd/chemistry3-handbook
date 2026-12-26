"""P5, Chapter 8, fig:fcp-cold-warm. The computed spectrum near 560 nm for 200 K and for 400 K."""

from _p5_08 import FULL, SHAKE, TURN, Frame, W, above, axes, figure, hill, page, say, says
from _p5_iodine import bands, vapour

H = 3.3


@figure("p5-08-cold-and-warm-iodine", size=(FULL, H), kind="spectrum",
        alt="Two computed spectra of iodine near 560 nanometres, one above the other. Above, at 200 kelvin: a row of tall bands, and the small bands between them are low. Below, at 400 kelvin: the bands between are nearly as tall as the others, and the whole curve is less empty between the bands.")
def draw(c):
    page(c, FULL, H)
    first, last = 1e7 / 572.5, 1e7 / 547
    hot = [k for k in bands(1).values() if first < k < last]
    for T, y, colour, share in ((200, 4.75, TURN, "0.22"), (400, 1.4, SHAKE, "0.46")):
        k, s = vapour(T, 16800, 19500, 1.0, 6.0)
        keep = (k >= first) & (k <= last)
        f = Frame(c, (first, last), (0, 1.12), (0.5, y, 13.1, y + 2.35))
        s = s / s[keep].max()
        hill(c, f, k[keep], s[keep], colour, 0.75)
        c.segment(f(first, 0), f(last, 0), width=0.9)
        for p in hot:
            top = f(p, 0) + (0, -0.12)
            c.path([top + (-0.09, -0.17), top, top + (0.09, -0.17)], closed=True, color=SHAKE, width=0.6, fill=SHAKE)
        say(c, 0.65, y + 2.35, f"{T} K, for each molecule with $v'' = 0$ there are {share} with $v'' = 1$", color=colour)
    f = Frame(c, (first, last), (0, 1), (0.5, 1.05, 13.1, 1.06))
    axes(c, f, (17500, 17600, 17700, 17800, 17900, 18000, 18100, 18200), left=False)
    say(c, 0.5, 0.3, "marks: the bands from $v'' = 1$", color=SHAKE)
    say(c, 6.0, 0.3, "wavenumber in cm⁻¹", color="mutedtext")
    says(c, W - 0.36, 0.3, "computed")
