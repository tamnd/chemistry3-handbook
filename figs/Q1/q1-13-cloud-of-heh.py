"""Q1, Chapter 13, fig:scf-cloud-of-heh. The cloud along the axis and as 2000 dots."""
from _q1_13 import FILL, FULL, SQUARE, TOTAL, R, density, dots, frame, np, nucleus, page, tint

from chb.figlib import figure

K = 1.2


@figure("q1-13-cloud-of-heh", size=(FULL, 3.4), kind="particles",
        alt="Top: the density along the axis of the ion, with a high peak at the helium and a small hill at the proton 1.4632 bohr away. "
            "Below, on the same scale: 2000 dots. They are dense round the helium, thin out on all sides and reach over the proton. About one dot in four is on the side of the proton.")
def cloud(c):
    page(c, FULL, 3.4)
    x0, y0 = 5.2, 2.75
    f = frame(c, (-2.6, 4.2), (0, 2.8), (x0 - 2.6 * K, 5.75, x0 + 4.2 * K, 8.15))
    x = np.linspace(-2.6, 4.2, 400)
    pts = f.pts(x, density(x))
    c.path([f(-2.6, 0), *pts, f(4.2, 0)], closed=True, color=None, fill=tint(SQUARE, 0.8), layer=FILL)
    c.path(pts, color=SQUARE, width=1.6)
    c.segment(f(-2.6, 0), f(4.2, 0), color="muted", width=0.8)
    c.text(f(0.6, 2.1), "density along the axis", pos="right", color=SQUARE)
    d = dots(2000)
    side = (d[:, 0] > R / 2).mean()
    assert len(d) == 2000 and 0.2 < side < 0.28
    for px, py in d:
        c.circle((x0 + K * px, y0 + K * py), 0.022, color=None, fill=SQUARE, layer=FILL)
    for place, name in ((0, "He"), (R, "H")):
        c.segment((x0 + K * place, y0 + 0.2), f(place, 0), color="muted", width=0.6, dash="dashed")
        nucleus(c, (x0 + K * place, y0), name, r=0.2 if name == "He" else 0.17)
    c.segment((10.6, 0.7), (10.6 + K, 0.7), color=TOTAL, width=1.2)
    c.text((10.6 + K / 2, 0.35), "1 bohr")
