"""Q2, Chapter 10, fig:irn-labels. The two measured curves over the computed curves of the two candidates."""

from _q2_10 import FULL, HYBRID, MEASURED, SMALL, Strip, curve, films, lines, page, words

from chb.figlib import figure


@figure("q2-10-labels-by-the-factor", size=(FULL, 3.5), kind="spectrum",
        alt="Two columns of three curves from 1600 to 700 wavenumbers. On top the measured films, bottle A left and bottle B right, in black. Below each one the "
            "computed curves of dimethyl ether and of anti ethanol. The tall bands of A stand over those of the ether. The tall band of B stands over none.")
def fig(c):
    page(c, FULL, 3.5)
    grid = [700 + 2 * i for i in range(451)]
    part = {"dimethyl ether": curve(lines("dimethyl-ether"), 40, 0.960, grid), "ethanol, anti": curve(lines("ethanol-anti"), 40, 0.960, grid)}
    for i, (letter, film) in enumerate((("A", "dimethyl-ether"), ("B", "ethanol"))):
        x0 = 0.3 + 6.85 * i
        got = [(w, v) for w, v in films(film) if 700 <= w <= 1600]
        for j, (name, points, hue) in enumerate(((f"bottle {letter}", got, MEASURED), *((n, p, HYBRID) for n, p in part.items()))):
            s = Strip(c, x0, x0 + 6.3, 6.45 - 2.6 * j, 2.0, left=1600, right=700, top=1.05 * max(v for _, v in points))
            s.axis(ticks=(1500, 1300, 1100, 900, 700), labels=j == 2, name="wavenumber / cm$^{-1}$" if j == 2 else "", drop=0.8)
            s.draw(points, color=hue, width=1.6)
            words(c, x0 + 6.3, 6.45 - 2.6 * j + 1.75, name, pos="left", color=hue, size=SMALL)
