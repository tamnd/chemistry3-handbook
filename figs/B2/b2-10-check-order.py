"""B2, Chapter 10, fig:rsp-check-order. Three carriers after a little oxygen."""

from _b2_10 import ELECTRON, OXYGEN, Plot, page, row
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-10-check-order", size=(FULL, H), kind="graph",
        alt="Loaded share in percent against time. Three curves start at 100. L falls first and deepest, K later and less, M last and least. At a "
            "time of about 6 the curve of L turns upwards, and then the others follow.")
def draw(c):
    page(c, FULL, H)
    times = [0.1 * k for k in range(121)]
    out = row(3, 3.0, times)
    p = Plot(c, (1.35, 1.45, 11.6, 5.75), (0, 12), (0, 100))
    p.axes(range(0, 13, 2), range(0, 101, 20), "time, mean hops", r"loaded share, \%")
    for j, (w, ink) in enumerate((("M", ELECTRON), ("K", "#7C3AED"), ("L", OXYGEN))):
        v = [100 * s[j] for s in out]
        p.points(times, v, ink, 1.8)
        i = min(range(len(v)), key=lambda q: v[q])
        p.text(times[i], v[i] - 6, r"\textbf{" + w + "}", ink)
