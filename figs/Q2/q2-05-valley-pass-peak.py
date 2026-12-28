"""Q2, Chapter 5, fig:sad-three-places. A ball gets a small push in a valley, on a pass and on a peak."""
from _q2_05 import BAD, FULL, GOOD, Camera, bead, figure, lines, np, page, patch

CAMERA = Camera(azimuth=-62, elevation=30)


@figure("q2-05-valley-pass-peak", size=(FULL, 2.5), kind="graph",
        alt="Three small curved lands in space, each with a ball in the middle. In the valley both arrows on the ball point back to the middle, green. On the pass the arrows along the ridge point back, green, and the arrows across it point away, red. On the peak all arrows point away, red.")
def chart(c):
    page(c, FULL, 2.5)
    for i, (a, b, name, words) in enumerate(((1, 1, "valley", ("it comes back",)), (1, -1, "pass", ("it comes back,", "or it is lost")), (-1, -1, "peak", ("it is lost",)))):
        def f(x, y, a=a, b=b):
            return 0.5 * (a * x * x + b * y * y)

        place = patch(c, CAMERA, f, (2.3 + 4.5 * i, 4.15 - 0.25 * (a + b)), k=1.3)
        for way, bend in (((1, 0), a), ((0, 1), b)):
            for s in (1, -1):
                far, near = (0.34, 0.82) if bend < 0 else (0.86, 0.4)
                t = np.linspace(far, near, 12)
                p = [place(s * u * way[0], s * u * way[1]) for u in t]
                color = GOOD if bend > 0 else BAD
                c.path(p[:-1], color=color, width=2.0)
                c.arrow(p[-3], p[-1], color=color, width=2.0)
        q = place(0, 0)
        bead(c, q + (0, 0.13), 0.2)
        lines(c, 2.3 + 4.5 * i, 1.35, name)
        lines(c, 2.3 + 4.5 * i, 0.9, *words, color="muted")
