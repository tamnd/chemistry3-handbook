"""Q2, Chapter 4, fig:min-to-and-fro. The end of two walks with a fixed factor in the left valley."""
from _q2_04 import BAD, FULL, HYBRID, MB, STRUT, figure, inside, land, lines, page, track


@figure("q2-04-to-and-fro", size=(FULL, 2.9), kind="graph",
        alt="Two enlarged maps of the left valley, a long narrow bowl that lies aslant. On the left map the walk with the factor 0.0002 creeps along the bottom in short steps. On the right map the walk with the factor 0.0006 comes to the lowest place and then jumps across the valley. The jumps grow, and in the end it goes to and fro between two sides.")
def chart(c):
    page(c, FULL, 2.9)
    levels = (-146.5, -145, -142, -138, -133, -127, -120, -112, -103, -93)
    for x0, t, steps, color in ((0.2, 0.0002, 157, HYBRID), (7.0, 0.0006, None, BAD)):
        path, done = MB.fixed(-0.75, 0.80, t)
        assert done == (steps is not None) and (steps is None or len(path) - 1 == steps)
        f = land(c, (-0.93, -0.37), (1.06, 1.56), (x0, 1.0, x0 + 6.3, 6.625), levels=levels, n=90)
        track(c, f, inside(f, path[:80]), color, width=1.1, r=1.6, first=False)
        c.point(f(-0.5582, 1.4417), color="ink", r=2.0)
        lines(c, x0 + 3.15, 0.5, f"factor {t:.4f}: " + (f"{steps} steps in all" if steps else "it never arrives"), color=color)
