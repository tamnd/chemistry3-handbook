"""Q2, Chapter 4, fig:min-newton-wrong. From a ridge the step of Newton goes up to the pass, and the walk that learns goes down."""
from _q2_04 import BAD, FULL, HYBRID, MB, STRUT, figure, height, land, lines, num, page, track


@figure("q2-04-where-newton-goes-wrong", size=(FULL, 3.0), kind="graph",
        alt="A piece of the map between the left and the middle valley. From one start a red walk goes a short way up to the high pass, marked with a cross, and stays there. A blue walk leaves the same start in the other direction and ends in the middle valley.")
def chart(c):
    page(c, FULL, 3.0)
    f = land(c, (-1.05, 0.25), (0.25, 0.85), (1.2, 0.95, 13.1, 6.44), levels=(-85, -80, -75, -70, -65, -60, -55, -50, -45, -41, -35, -28, -20), xticks=(-1, -0.75, -0.5, -0.25, 0), yticks=(0.4, 0.6, 0.8), n=130)
    p, red = (-0.75, 0.55), [(-0.75, 0.55)]
    for _ in range(4):
        x, y = p
        _, gx, gy, xx, xy, yy = MB.surface(x, y)
        d = xx * yy - xy * xy
        p = (x - (yy * gx - xy * gy) / d, y - (xx * gy - xy * gx) / d)
        red.append(p)
    assert [round(height(*q), 2) for q in red] == [-43.52, -41.26, -40.69, -40.66, -40.66]
    blue, done, _ = MB.learned(-0.75, 0.55)
    assert done and len(blue) == 11 and MB.valley(*blue[-1]) == "middle valley"
    track(c, f, blue, HYBRID, width=1.6, r=2.0, first=False)
    track(c, f, red, BAD, width=1.6, r=2.0)
    q = f(*red[-1])
    c.text(q + (0.0, 0.42), STRUT + f"high pass, {num(height(*red[-1]), 1)}", gap=0, color=BAD, halo=True)
    c.text(f(-0.75, 0.55) + (-0.15, -0.38), STRUT + f"start, {num(height(-0.75, 0.55), 1)}", gap=0, halo=True)
    c.text(f(-0.05, 0.467) + (0.2, 0.4), STRUT + "middle valley, −80.8", gap=0, color=HYBRID, halo=True)
