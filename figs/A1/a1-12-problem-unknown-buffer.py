"""A1, Chapter 12, fig:elc-lost-label. The change of the pH of three buffers with the temperature, counted from 25 °C."""

from _a1_12 import ANALYTE, PRODUCT, STRUT, TITRANT, W, dot, page, phosphate

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

# Wu, Koch and others 1988: SRM 185f (phthalate) and SRM 187c (borax)
PHTHALATE = ((0, 4.006), (5, 4.001), (10, 3.999), (15, 3.999), (20, 4.001), (25, 4.006), (30, 4.012), (35, 4.021), (37, 4.025), (40, 4.031), (45, 4.043), (50, 4.057))
BORAX = ((0, 9.463), (5, 9.395), (10, 9.333), (15, 9.277), (20, 9.226), (25, 9.180), (30, 9.139), (35, 9.102), (40, 9.070), (45, 9.042), (50, 9.018))
ROWS = (("borax", BORAX, TITRANT, "solid"), ("two phosphates", phosphate(), ANALYTE, "solid"), ("phthalate", PHTHALATE, PRODUCT, "solid"))


@figure("a1-12-problem-unknown-buffer", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Three curves that meet at zero at 25 degrees. Borax falls from plus 0.28 at 0 degrees to minus 0.16 at 50 degrees. Two phosphates fall from plus 0.09 at 5 degrees to minus 0.03. Phthalate stays within "
            "0.01 up to 30 degrees and reaches plus 0.05 at 50 degrees.")
def label(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 62), (-0.2, 0.3), box=(1.6, 1.1, W - 0.4, 6.0))
    f.axes("", "", xticks=range(0, 51, 5), yticks=[k / 20 for k in range(-4, 7)], yticklabels=[("$-$" if k < 0 else "+" if k else "") + f"{abs(k) / 20:.2f}" if k % 2 == 0 else "" for k in range(-4, 7)], grid=True)
    c.segment(f(0, 0), f(62, 0), color="ink", width=0.9)
    c.text((W - 0.4, 0.3), STRUT + "temperature in °C", pos="left", gap=0)
    c.text((1.6, 6.5), STRUT + "change of the pH from 25 °C", pos="right", gap=0)
    for name, rows, ink, dash in ROWS:
        base = dict(rows)[25]
        pts = [f(t, p - base) for t, p in rows]
        c.path(pts, color=ink, width=1.5, dash=dash)
        for p in pts:
            dot(c, *p, ink, 0.09)
        c.text(pts[-1], STRUT + name, pos="right", gap=6, color=ink)
