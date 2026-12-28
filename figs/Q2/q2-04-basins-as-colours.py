"""Q2, Chapter 4, fig:min-basins. The starts of a grid, coloured by the valley in which the walk that learns ends."""
from _q2_04 import BACK, FULL, LEFT, MIDDLE, RIGHT, STRUT, figure, frame, height, num, page, pl, rows, tint


@figure("q2-04-basins-as-colours", size=(FULL, 3.6), kind="graph",
        alt="The map of the test surface as a mosaic of 2475 small squares. Blue squares, half of all, fill the upper part and end in the left valley. Brown ones fill a broad band from the lower left through the middle. Green ones fill the lower right. The brown area lies between the other two and reaches far to the upper right.")
def chart(c):
    page(c, FULL, 3.6)
    box = (1.1, 0.75, 10.35, 8.95)
    f = frame(c, (-1.525, 1.225), (-0.225, 2.025), box)
    count = {"L": 0, "M": 0, "R": 0}
    color = {"L": tint(LEFT, 0.55), "M": tint(MIDDLE, 0.5), "R": tint(RIGHT, 0.5)}
    for r in rows("Q2", "muller-brown", "extract", "basins.csv"):
        y = float(r.pop("y"))
        run = []
        for x, k in r.items():
            count[k] += 1
            if run and run[-1][0] == k:
                run[-1][2] = float(x)
            else:
                run.append([k, float(x), float(x)])
        for k, a, b in run:
            p, q = f(a - 0.025, y - 0.025), f(b + 0.025, y + 0.025)
            c.polygon([tuple(p), (q[0], p[1]), tuple(q), (p[0], q[1])], color=None, fill=color[k], layer=BACK)
    assert count == {"L": 1240, "M": 777, "R": 458}
    for z in (-120, -100, -80, -60, -40, 0, 80):
        for p in pl.contour(height, (*f.xr, *f.yr), z, n=110):
            c.path(f.pts(p[:, 0], p[:, 1]), color="#374151", width=0.5)
    x0, y0, x1, y1 = box
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.8)
    for t in (-1.5, -1, -0.5, 0, 0.5, 1):
        c.text((f(t, 0)[0], y0 - 0.28), num(t, 1), size="footnotesize")
    for t in (0, 0.5, 1, 1.5, 2):
        c.text((x0 - 0.12, f(0, t)[1]), num(t, 1), pos="left", gap=0, size="footnotesize")
    for r in rows("Q2", "muller-brown", "extract", "places.csv"):
        if "valley" in r["place"]:
            c.point(f(float(r["x"]), float(r["y"])), color="ink", r=3.0)
    for i, (k, name) in enumerate((("L", "left valley"), ("M", "middle valley"), ("R", "right valley"))):
        y = 7.6 - 1.7 * i
        c.polygon([(10.75, y - 0.18), (11.1, y - 0.18), (11.1, y + 0.18), (10.75, y + 0.18)], color=None, fill=color[k])
        c.text((11.22, y), STRUT + name, pos="right", gap=0)
        c.text((11.22, y - 0.45), STRUT + f"{count[k]} starts", pos="right", gap=0, color="muted")
