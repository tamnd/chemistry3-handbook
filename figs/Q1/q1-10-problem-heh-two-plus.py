"""Q1, Chapter 10, fig:ion-problem-heh. The two lowest curves of one electron with a helium nucleus and a proton, exact."""

from _q1_10 import GREY, INK, ION, NARROW, TOTAL, exact, figure, frame, level_axis, np, page, text, upright

H = 3.1
ROWS = [(float(r["R_bohr"]), float(r["E_lowest"]), float(r["E_second"])) for r in ION.table("heh")]
XS = np.concatenate([np.arange(1.0, 2, 0.04), np.arange(2, 4, 0.125), np.arange(4, 10.1, 0.5)])
CURVES = [[(float(r), exact(float(r), s, 2.0, 1.0)[0]) for r in XS] for s in (0, 1)]
for r, a, b in ROWS:
    assert abs(exact(r, 0, 2.0, 1.0)[0] - a) < 1e-6 and abs(exact(r, 1, 2.0, 1.0)[0] - b) < 1e-6


@figure("q1-10-problem-heh-two-plus", size=(NARROW, H), kind="graph",
        alt="Two energy curves against the distance of the helium nucleus and the proton. The lower one falls from minus 1.0 at 1 bohr towards a dashed line at minus 2 and has no valley. The upper one falls steeply to a shallow valley near 4 bohr at minus 0.53 and rises to a dashed line at minus 0.5.")
def heh(c):
    page(c, NARROW, H)
    f = frame(c, (1, 10), (-2.2, 0.2), (1.5, 0.95, 12.2, 6.9))
    upright(c, f, (-2.0, -1.5, -1.0, -0.5, 0), name="E")
    level_axis(c, f, range(1, 9))
    for v in (-2, -0.5):
        c.segment(f(1, v), f(10, v), color=GREY, width=0.9, dash="dashed")
    for pts, name, w in zip(CURVES, ("lowest state", "second state"), ((5.5, -1.62), (5.5, -0.32)), strict=True):
        c.path([f(*p) for p in pts if p[1] <= 0.2], color=TOTAL, width=1.9)
        text(c, *f(*w), name, INK, gap=0)
