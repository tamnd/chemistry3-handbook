"""P8, Chapter 8: a model of a ball with sixty molecules, made with random numbers."""

from _p8_08 import BACK, FILL, HEAD, MAIN, TAIL, figure, math, page, random_ball, says, sign, tint, words

TURN, TILT = math.radians(25), math.radians(20)
S = 1.32                                     # centimetres for one nanometre


def seen(p):
    """A point of the ball on the page, with its depth: large is near."""
    x, y, z = p
    x, z = x * math.cos(TURN) + z * math.sin(TURN), -x * math.sin(TURN) + z * math.cos(TURN)
    y, z = y * math.cos(TILT) - z * math.sin(TILT), y * math.sin(TILT) + z * math.cos(TILT)
    return x, y, z


BALL = random_ball()
assert len(BALL) == 60


@figure("p8-08-real-ball", size=(12.6 / 2.54, 2.95), kind="molecule-3d",
        alt="Two views of one model ball. Left, the whole ball: sixty red heads lie on the outside with gaps, and yellow tails show "
            "between them. Right, the front half is taken away: the tails fill the inside like tangled yarn, and none of them runs "
            "straight to the middle.")
def ball(c):
    page(c, 12.6 / 2.54, 2.95)
    for k, x0 in enumerate((3.3, 9.2)):
        things = []
        for h, way in BALL:
            hx = seen(h)
            if k and hx[2] > 0.15:
                continue
            pts = [seen(p) for p in way]
            things.append((hx[2], "head", hx, pts[0]))
            for a, b in zip(pts[:-1], pts[1:], strict=True):
                things.append(((a[2] + b[2]) / 2, "tail", a, b))
        for z, what, a, b in sorted(things, key=lambda t: t[0]):
            fade = max(0.0, min(0.62, 0.31 - 0.16 * z))
            layer = BACK if z < -0.9 else FILL if z < 0.4 else MAIN
            pa, pb = ((x0 + S * q[0], 3.95 + S * q[1]) for q in (a, b))
            if what == "tail":
                c.segment(pa, pb, color=tint(TAIL, fade), width=1.7 + 0.3 * z, layer=layer)
            else:
                c.segment(pa, pb, color=tint(TAIL, fade), width=1.6, layer=layer)
                c.circle(pa, 0.17 + 0.02 * z, fill=tint(HEAD, fade), color="white", width=0.5, layer=layer)
                if z > 0.4:
                    sign(c, pa, 0.09, -1)
        words(c, x0, 0.75, ("the whole ball", "without its front half")[k])
    says(c, 12.5, 0.25, "model, made with random numbers")
