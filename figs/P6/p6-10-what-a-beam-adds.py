"""P6, Chapter 10, fig:vir-beam. Three paths past a fixed atom, computed with the smooth curve."""

from _p6_10 import ENERGY, FACTOR, FULL, GREY, SMALL, SMOOTH, STORE, WAY, atan2, ball, hypot, page, pi, smooth_energy, sqrt, words

from chb.figlib import figure


@figure("p6-10-what-a-beam-adds", size=(FULL, 2.6), kind="drawing",
        alt="An atom is held in the middle. Three others come from the left on parallel lines. The nearest one bounces off "
            "and flies up. The middle one is pulled in and bends down a little. The far one goes on nearly straight.")
def fig(c):
    page(c, FULL, 2.6)
    def path(b, fast=300.0, x=-1.6, h=0.0004):
        """The path in nm of an atom with the energy `fast` in K times k that aims b beside the centre. The mass is one half."""
        p, v, out = (x, b), (2 * sqrt(fast), 0.0), [(x, b)]

        def pull(q):
            r = hypot(*q)
            s = (SMOOTH[0] / r) ** 6
            k = 2 * 24 * SMOOTH[1] * (2 * s * s - s) / r**2
            return k * q[0], k * q[1]
        a, t = pull(p), h / sqrt(fast)
        while hypot(*p) < 1.62 or p[0] * v[0] + p[1] * v[1] < 0:
            p = (p[0] + v[0] * t + a[0] * t * t / 2, p[1] + v[1] * t + a[1] * t * t / 2)
            n = pull(p)
            v, a = (v[0] + (a[0] + n[0]) * t / 2, v[1] + (a[1] + n[1]) * t / 2), n
            out.append(p)
            if len(out) > 40000:
                raise AssertionError("the path does not end")
        assert abs((v[0] ** 2 + v[1] ** 2) / 4 + smooth_energy(hypot(*p)) - fast) < 1
        return out, atan2(v[1], v[0]) * 180 / pi

    x0, y0, u = 6.6, 2.3, 3.4
    ball(c, x0, y0, 0.17 * u, color=STORE)
    words(c, x0, y0 - 0.95, "held fast", color=STORE)
    turned = []
    for b, color, name in ((0.15, ENERGY, "near: bounces off"), (0.44, FACTOR, "middle: pulled in"), (0.8, WAY, "far: nearly straight")):
        pts, angle = path(b)
        turned.append(angle)
        pts = [(x0 + u * x, y0 + u * y) for x, y in pts[::60] if y0 + u * y < 6.3]
        c.path(pts[:-1], color=color, width=1.8, arrow="->")
        ball(c, x0 - 5.75, y0 + u * b, 0.17, color=color)
        words(c, x0 - 5.4 if b < 0.8 else x0 + 0.4, y0 + u * b + 0.27, name, pos="right", color=color, size=SMALL)
    assert turned[0] > 60 and -40 < turned[1] < -8 and -4 < turned[2] < 0
    words(c, 9.5, 5.9, "energy of the flight: 300 K times $k$", size=SMALL, color=GREY)
