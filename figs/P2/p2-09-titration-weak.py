"""P2, Chapter 9, fig:buf-titration-weak. The titration of ethanoic acid, with the particles at four points."""

from _p2_09 import KA, partner, titrate

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

BOXES = ((0.0, 12, 0, 0), (12.5, 6, 6, 0), (25.0, 0, 12, 0), (37.5, 0, 12, 6))   # mL, then HA, A- and OH-
assert all((ha + a, a + oh) == (12, round(12 * v / 25)) for v, ha, a, oh in BOXES)
PH = [titrate(v, (KA,)) for v, *_ in BOXES]
assert [round(p, 2) for p in PH] == [2.88, 4.76, 8.73, 12.30], PH


@figure("p2-09-titration-weak", size=(FULL, 3.6), kind="graph", aspect="auto",
        alt="The pH against the volume of sodium hydroxide that goes into 25 mL of ethanoic acid, both 0.10 mol/L. The curve "
            "starts at 2.88, is flat around 4.76 at 12.5 mL, jumps at 25.0 mL, where the pH is 8.73, and bends over to "
            "12.3 at 37.5 mL. Above it four boxes: 12 molecules of the acid; 6 molecules and 6 ions of the base; 12 ions; "
            "12 ions and 6 hydroxide ions.")
def titration_weak(c):
    pl.plot_frame(c, 0, 40, 0, 14, x="\\mathrm{NaOH\\ added}", y="\\mathrm{pH}", xunit="mL", xticks=(0, 12.5, 25, 37.5),
                  xticklabels=("0", "12.5", "25.0", "37.5"), yticks=range(0, 15, 2))
    c.curve([(k / 10, titrate(k / 10, (KA,))) for k in range(240)]
            + [(24 + k / 100, titrate(24 + k / 100, (KA,))) for k in range(200)]
            + [(26 + k / 10, titrate(26 + k / 10, (KA,))) for k in range(140)], color="accent", width=1.8)
    # the boxes: r is the radius in units of x; one unit of y is about 40/14 units of x wide
    sx, sy = 40.0, 14.0
    ratio = 1.52 * sy / sx                              # how much y belongs to one unit of x on the page
    for (v, ha, a, oh), p in zip(BOXES, PH, strict=True):
        c.point((v, p), color="ink", r=3)
        c.label((v, p), f"{p:.2f}", pos="above left" if v == 25 else "below right", tick=True, gap=4)
        x0, y0, high = max(v - 4.3, -1.6), 15.2, 8.6 * ratio * 0.8
        c.path([(x0, y0), (x0 + 8.6, y0), (x0 + 8.6, y0 + high), (x0, y0 + high)], closed=True, width=0.8)
        kinds = ["HA"] * ha + ["A-"] * a + ["OH-"] * oh
        order = sorted(range(len(kinds)), key=lambda k: (k * 7) % len(kinds)) if len(kinds) > 12 else [
            (k * 5) % len(kinds) for k in range(len(kinds))]
        rows = 3 if len(kinds) == 12 else 4
        cols = 4 if len(kinds) == 12 else 5
        for n, k in enumerate(order):
            i, j = n % cols, n // cols
            at = (x0 + 8.3 * (i + 0.5) / cols, y0 + high * (j + 0.5) / rows)
            dot(c, kinds[k], at, 0.72 if cols == 4 else 0.62, ratio)


def dot(c, kind, at, r, ratio):
    """One particle; a circle of the page is an ellipse in the units of the graph."""
    c_ = Scaled(c, at, ratio)
    if kind == "OH-":
        c_.circle(at, 0.72 * r, n=36, fill="#2F5D9B", color="ink", width=0.7)
    else:
        partner(c_, at, kind, r=r)


class Scaled:
    """Draws round things in a frame with two scales: y grows by `ratio` around the point `at`."""

    def __init__(self, c, at, ratio):
        self.c, self.at, self.ratio = c, at, ratio

    def put(self, p):
        """The point of the graph for a point of the drawing."""
        return p[0], self.at[1] + (p[1] - self.at[1]) * self.ratio

    def circle(self, p, r, n=36, **kw):
        import math
        self.c.path([self.put((p[0] + r * math.cos(2 * math.pi * k / n), p[1] + r * math.sin(2 * math.pi * k / n)))
                     for k in range(n)], closed=True, **kw)

    def segment(self, p, q, **kw):
        self.c.segment(self.put(p), self.put(q), **kw)
