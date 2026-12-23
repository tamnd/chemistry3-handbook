"""S13, Chapter 2, fig:foi-hard-wall. Wrong and right: a ball that bounces off a wall, and a particle that turns without a
touch. The way on the right is computed."""

from _s13_02 import BACKWAY, PROTON, WAY, alpha, clip, way

from chb.figlib import FULL, figure


@figure("s13-02-misconception-hard-wall", size=(FULL, 1.5), panels=2, kind="drawing",
        alt="Left, crossed out: a ball hits a wall and bounces back. Right: an alpha particle slows down, turns before it reaches the "
            "nucleus and goes back, with a gap between the turn and the nucleus.")
def hard_wall(a, b):
    for c in (a, b):
        c.view(-4.2, 3.2, -1.9, 1.9)
    a.polygon([(0.6, -1.7), (1.3, -1.7), (1.3, 1.7), (0.6, 1.7)], fill="#D6B08C", color="#7C5A3A", width=0.8)
    for y in (-1.13, -0.57, 0, 0.57, 1.13):
        a.segment((0.6, y), (1.3, y), color="#7C5A3A", width=0.5)
    a.segment((-3.6, 1.0), (0.42, 0.05), color=WAY, width=1.1)
    a.arrow((0.42, 0.05), (-3.6, -0.9), color=WAY, width=1.1)
    a.circle((0.4, 0.05), 0.17, fill="#4B5563", color="white", width=0.5)
    a.segment((-3.9, -1.7), (2.9, 1.7), color="#DC2626", width=2.0)
    a.segment((-3.9, 1.7), (2.9, -1.7), color="#DC2626", width=2.0)
    line, turn = way(0.12)
    assert turn > 150
    q = [(1.1 * x, 1.1 * y) for x, y in clip(line, -3.4, 3, -1.8, 1.8)]
    b.path([(-0.0 + x, y) for x, y in q[::4]] + [q[-1]], color=BACKWAY, width=1.4, arrow="->")
    alpha(b, q[0][0] - 0.15, q[0][1], 0.15)
    b.circle((0.6, 0), 0.17, fill=PROTON, color="white", width=0.5)
    b.segment((0.5, 0), (0.7, 0), color="white", width=0.9)
    b.segment((0.6, -0.1), (0.6, 0.1), color="white", width=0.9)
    b.text((0.6, -0.2), "nucleus", pos="below", gap=3)
    a.caption, b.caption = "wrong: a hit on a wall", "right: a push with no touch"
