"""O3, Chapter 10, fig:may-two-runs. Two runs of DMAP and the fan of all lines that an error of 0.1 allows."""

from _o3_10 import GREY, IN, UNDER, dots, np, page, plot, points, spot, tint, words

from chb.figlib import FULL, figure

H = 3.0
D = dict(points("DMAP"))
A, B, ERR = -9.45, -5.53, 0.1


def line(e):
    u = (e - A) / (B - A)
    return (1 - u) * D[A] + u * D[B], ERR * (abs(u) + abs(1 - u))


@figure("o3-10-two-runs-one-partner", size=(FULL, H), kind="graph",
        alt="Two points at E = -9.45 and E = -5.53 with a line through them. A grey fan around the line is narrow between the points and opens on both sides, most at E = 0.")
def fan(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 12.4, 6.5), (-14, 1), (0, 11), range(-14, 2, 2), range(0, 12, 2))
    es = np.linspace(-14, 1, 91)
    up, low = [line(e)[0] + line(e)[1] for e in es], [line(e)[0] - line(e)[1] for e in es]
    c.polygon([*f.pts(es, up), *f.pts(es, low)[::-1]], fill=tint(GREY, 0.7), color=None, layer=UNDER)
    f.curve(lambda e: line(e)[0], -14, 1, color=IN, width=1.4)
    dots(c, f, [(A, D[A]), (B, D[B])], r=0.1)
    for e, s in ((A, 1), (B, 1)):
        p = spot(f, e, D[e])
        words(c, p[0] - 0.15, p[1] + 0.4, f"$({e};\\ {D[e]})$", "ink", "left")
    y, w = line(0)
    p, q = spot(f, 0, y - w), spot(f, 0, y + w)
    c.arrow(p, q, color="ink", width=0.9, both=True)
    words(c, p[0] + 0.1, p[1] - 0.35, f"at $E = 0$: $\\pm {w:.1f}$", "ink")
