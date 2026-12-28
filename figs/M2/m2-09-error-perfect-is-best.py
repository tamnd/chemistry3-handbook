"""The wrong idea that the perfect crystal is the stable one, beside the curve of the Gibbs energy."""

from _m2_vac import *


@figure("m2-09-error-perfect-is-best", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left, with a cross: a line that only rises with the share of empty places, with a ball at its left end, at a share of zero. Right, with a hook: the curve falls first, has its lowest point at 4.6 in a million, and then rises. The ball lies in the lowest point.")
def best(c):
    page(c, FULL, 2.6)
    for x0, title, right in ((0.95, "“each fault only costs”", False), (7.9, "cost minus gain, at 1000 K", True)):
        words(c, x0 + 2.6, 6.2, title)
        at = plot(c, x0, 1.25, 5.2, 4.3, (0, 12), (-90, 40), [0, 4, 8, 12], [], "empty places in a million", "", grid=False, below=0.85)
        c.segment(at(0, 0), at(12, 0), color="#D5D9DE", width=0.8)

        def f(x, r=right):
            return (cost(x * 1e-6) - gain(x * 1e-6, 1000)) * 1000 if r else 2.2 * x
        if right:
            c.path([at(12 * (k / 90) ** 2, f(12 * (k / 90) ** 2)) for k in range(91)], color=TEAL, width=2.2)
        else:
            curve(c, at, f, 0, 12, ROSE, 2.2, 2)
        low = share(1000, 0) * 1e6 if right else 0
        p = at(low, f(low))
        c.circle((p[0], p[1] + 0.2), 0.17, fill="ink", color="ink")
        (hook if right else cross)(c, x0 + 4.7, 5.25 if right else 2.6, 0.2)
        words(c, at(low, 0)[0] + (0 if right else 0.3), p[1] + 0.75, "4.6" if right else "none", "center" if right else "right")
