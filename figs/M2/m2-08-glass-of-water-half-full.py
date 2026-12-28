"""M2, Chapter 8, fig:mse-bottle. Bottles as a picture for full and partly full bands."""

from _m2_08 import BACK, FULL, PLUS, figure, math, page, say, tint


def bottle(c, x, y, tilt, fill, w=1.0, h=2.6):
    """A closed bottle around (x, y), turned by tilt, with water up to the share fill. The water keeps its top level."""
    ca, sa = math.cos(tilt), math.sin(tilt)
    body = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    turned = [(x + a * ca - b * sa, y + a * sa + b * ca) for a, b in body]
    lo, hi = min(p[1] for p in turned), max(p[1] for p in turned)

    def below(level):
        out = []
        for p, q in zip(turned, turned[1:] + turned[:1], strict=True):
            if p[1] <= level:
                out.append(p)
            if (p[1] - level) * (q[1] - level) < 0:
                s = (level - p[1]) / (q[1] - p[1])
                out.append((p[0] + s * (q[0] - p[0]), level))
        return out

    def area(poly):
        return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1], strict=True))) / 2 if len(poly) > 2 else 0

    a, b = lo, hi
    for _ in range(50):
        m = (a + b) / 2
        a, b = (m, b) if area(below(m)) < fill * w * h else (a, m)
    if fill:
        c.polygon(below(b), color=None, fill=tint(PLUS, 0.65), layer=BACK)
    c.polygon(turned, color="ink", width=1.3)
    cap = [(-w / 4, h / 2), (w / 4, h / 2), (w / 4, h / 2 + 0.22), (-w / 4, h / 2 + 0.22)]
    c.polygon([(x + p * ca - q * sa, y + p * sa + q * ca) for p, q in cap], color="ink", width=1.0, fill="muted")


@figure("m2-08-glass-of-water-half-full", size=(FULL, 2.6), kind="drawing",
        alt="Three pairs of closed bottles, upright and tilted. The half full bottle: when it is tilted, the water moves to one side. The full bottle: it looks the same tilted. The "
            "full bottle with an empty one above it: a few drops in the upper one move, and a bubble in the lower one moves too.")
def bottles(c):
    page(c, FULL, 2.6)
    for x in (4.45, 8.95):
        c.segment((x, 0.5), (x, 6.2), color="muted", width=0.6)
    bottle(c, 1.2, 3.6, 0, 0.5)
    bottle(c, 3.05, 3.6, -0.45, 0.5)
    say(c, 2.2, 1.35, "half full: tilt it,", "and the water goes", "to one side")
    bottle(c, 5.6, 3.6, 0, 1)
    bottle(c, 7.55, 3.6, -0.45, 1)
    say(c, 6.7, 1.35, "full: tilt it,", "and nothing", "moves")
    bottle(c, 10.2, 2.95, -0.25, 0.985, w=0.8, h=1.75)
    bottle(c, 10.2, 5.3, -0.25, 0.06, w=0.8, h=1.75)
    c.text((11.15, 5.2), r"\strut some drops", pos="right", gap=0)
    c.text((11.15, 2.95), r"\strut a bubble", pos="right", gap=0)
    say(c, 11.2, 1.35, "some drops went up:", "now both bottles", "can answer")
