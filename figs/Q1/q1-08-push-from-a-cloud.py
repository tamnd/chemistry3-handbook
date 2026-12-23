"""Q1, Chapter 8, fig:hli-push-from-a-cloud, the still picture of interactive/push-from-a-cloud: an electron at x = 1 in a cloud."""

from _q1_08 import FILL, INK, NEAR, PUSH, SQUARE, electron, frame, inside, math, np, nucleus, page, text, tint

from chb.figlib import figure

H = 2.6
AT = 1.0


@figure("q1-08-push-from-a-cloud", size=(NEAR, H), kind="graph",
        alt="Left: a round cloud with a nucleus in the middle and an electron at the distance x equals 1. The part of the cloud that is nearer to the nucleus is darker. An arrow pushes the electron outward. "
            "Right: the share of the cloud inside x rises from 0 to 1. It is 0.32 at x equals 1 and 0.76 at x equals 2.")
def push(c):
    page(c, NEAR, H)
    x0, y0, k = 2.85, 3.4, 1.05
    n = 22
    rings = sorted([2.6 * (1 - i / n) for i in range(n)] + [AT], reverse=True)
    for r in rings:
        dense = math.exp(-1.1 * r)
        near = r <= AT + 1e-9
        white = 0.97 - 0.45 * dense if not near else 0.62 - 0.5 * dense
        c.circle((x0, y0), r * k, n=100, color=None, fill=tint(SQUARE, white), layer=FILL)
    c.circle((x0, y0), AT * k, n=100, color=SQUARE, width=1.2)
    nucleus(c, x0, y0, r=0.12)
    t = math.radians(32)
    p = np.array([x0 + AT * k * math.cos(t), y0 + AT * k * math.sin(t)])
    u = np.array([math.cos(t), math.sin(t)])
    c.arrow(p + 0.15 * u, p + 1.15 * u, color=PUSH, width=1.8)
    electron(c, *p, r=0.16)
    text(c, x0, 0.4, "only the dark part pushes", INK)
    f = frame(c, (0, 4), (0, 1), (7.0, 1.05, 11.8, 5.75))
    f.axes("x", "q", "", "", xticks=(0, 1, 2, 3, 4), yticks=(0, 0.5, 1), over=0.3)
    f.curve(inside, 0, 4, color=SQUARE, width=2.0)
    for x, pos in ((1, "right"), (2, "right")):
        c.path([f(x, 0), f(x, inside(x))], color=INK, width=0.6, dash="dashed")
        c.point(f(x, inside(x)), r=2.4, color=INK)
        text(c, *f(x, inside(x)), f"{inside(x):.2f}", INK, pos, gap=6)
