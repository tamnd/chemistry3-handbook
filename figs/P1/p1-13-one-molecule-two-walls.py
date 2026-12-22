"""P1, Chapter 13, fig:gas-one-molecule-two-walls. The way of one ball in a box, and the push at one hit."""

from _p1_13 import AIR, PUSH

from chb.figlib import FULL, figure

L, HIGH = 12.0, 7.0
VX, VY = 1.0, 0.24                                      # the direction of the ball


def way(x, y, legs):
    """The corners of the way of a ball that starts to the right, for some hits on the walls."""
    pts, sx, sy = [(x, y)], 1, 1
    for _ in range(legs):
        t = min((L - x if sx > 0 else x) / VX, (HIGH - y if sy > 0 else y) / VY)
        x, y = x + sx * t * VX, y + sy * t * VY
        pts.append((x, y))
        if x > L - 1e-9 or x < 1e-9:
            sx = -sx
        else:
            sy = -sy
    return pts


@figure("p1-13-one-molecule-two-walls", size=(FULL, 2.5), panels=2, ratios=(1.45, 1), kind="drawing",
        alt="Left: a ball goes to and fro between the left and the right wall of a box of the length L, and also up and "
            "down. Right: at a hit on the right wall the velocity to the right turns round and the velocity along the "
            "wall stays. The wall gets the push two m v x.")
def one_molecule_two_walls(c, d):
    c.polygon([(0, 0), (L, 0), (L, HIGH), (0, HIGH)], width=1.2)
    pts = way(1.4, 1.0, 5)
    c.path(pts, color=AIR, width=0.8, dash="dashed")
    for a, b in zip(pts[:-1], pts[1:], strict=True):
        m = [(p + 1.2 * q) / 2.2 for p, q in zip(a, b, strict=True)]
        c.arrow([p + 0.85 * (q - p) for p, q in zip(a, m, strict=True)], m, color=AIR, width=0.8)
    c.circle(pts[0], 0.24, color=AIR, fill=AIR)
    for p in pts[1:-1]:
        if p[0] > L - 1e-9:
            c.arrow((L, p[1]), (L + 1.7, p[1]), color=PUSH, width=1.8)
    c.arrow((L / 2 - 0.5, -0.9), (0, -0.9), width=0.6)
    c.arrow((L / 2 + 0.5, -0.9), (L, -0.9), width=0.6)
    c.label((L / 2, -0.9), "$l$", pos="center")
    c.view(-0.4, L + 2.2, -1.6, HIGH + 0.4)

    w = 5.6
    d.segment((w, 0), (w, HIGH), width=1.6)
    hit = (w - 0.3, 3.5)
    near, far = (0.6, 0.3), (3.4, 1.7)                  # on the way of the ball, from the hit
    for sign, name, speed in ((-1, "before", "v_x"), (1, "after", "-v_x")):
        a, b = (hit[0] - near[0], hit[1] + sign * near[1]), (hit[0] - far[0], hit[1] + sign * far[1])
        p, q = (b, a) if sign < 0 else (a, b)
        d.arrow(p, q, color=AIR, width=1.4)
        y = b[1] + sign * 0.35
        d.arrow((p[0], y), (q[0], y), color="muted", width=1.0)
        d.label(((a[0] + b[0]) / 2, y + sign * 0.6), speed, pos="center", color="muted")
        d.text((b[0] - 0.95, b[1]), name, size="footnotesize")
    d.circle(hit, 0.26, color=AIR, fill=AIR)
    d.arrow((w, hit[1]), (w + 2.4, hit[1]), color=PUSH, width=2.0)
    d.label((w + 1.3, hit[1] + 0.75), "2mv_x", pos="center", color=PUSH)
    d.view(0, w + 3.0, -1.6, HIGH + 0.4)
