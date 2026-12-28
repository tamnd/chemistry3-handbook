"""P9, One page of P4 and P5, fig:p9-one-page. A rate, a lifetime, a chain, a cage, a shadow, frozen nuclei."""

from _p9_00 import (
    DONE,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    SHINE,
    STAR,
    Plot,
    figure,
    math,
    np,
    page,
    tint,
    way,
    words,
)

H, W, T = 3.5, 4.3, 4.25
assert round(math.exp(-1), 2) == 0.37
assert round(1e9 / (2e8 + 3e8), 1) == 2.0


def frame(c, k, head):
    x, y = 0.08 + (k % 3) * (W + 0.17), 2.54 * H - 0.05 - T - (k // 3) * (T + 0.2)
    c.rounded_rect(x, y, x + W, y + T, 0.12, color="light", width=0.9, fill="#ffffff")
    words(c, x + 0.15, y + T - 0.32, rf"\textbf{{{k + 1}}}  {head}", pos="right", color=GLOW)
    return x, y


@figure("p9-00-one-page", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Six panels. 1, rates add: a stream parts into two ways with 2 and 3 as rate constants, and two of five go up. 2, a lifetime: a falling curve, a model, that has 37 percent left after one lifetime. "
            "3, a chain: one photon starts a wheel, and the wheel turns many times before it ends. 4, a cage: two pieces of a broken molecule between neighbours that hold them. "
            "5, a shadow: light goes through a box with small discs and comes out weaker. 6, frozen nuclei: an arrow goes straight up from a lower valley to the wall of a higher valley that stands a little to the right.")
def six(c):
    page(c, FULL, H)

    x, y = frame(c, 0, "Rates add")
    m = y + 2.05
    for side, w, ink, t in ((1, 0.4, GLOW, "2 of 5"), (-1, 0.6, HEAT, "3 of 5")):
        u = np.linspace(0, 1, 40)
        s = u * u * (3 - 2 * u)
        base = m + (0.3 if side > 0 else -0.2)
        mid = base + side * 0.75 * s
        px = x + 1.2 + 1.3 * u
        c.polygon([*zip(px, mid + w / 2, strict=True), *zip(px[::-1], mid[::-1] - w / 2, strict=True)], fill=tint(ink, 0.55), color=ink, width=0.8)
        words(c, x + 2.65, base + side * 0.75, t, pos="right", color=ink)
    c.polygon([(x + 0.25, m - 0.5), (x + 1.2, m - 0.5), (x + 1.2, m + 0.5), (x + 0.25, m + 0.5)], fill=tint(STAR, 0.7), color=STAR, width=0.8)
    words(c, x + 0.72, m, "all")
    words(c, x + W / 2, y + 0.35, "share $= k_1/(k_1+k_2)$")

    x, y = frame(c, 1, "A lifetime")
    f = Plot(c, (x + 0.75, y + 0.95, x + 3.95, y + 3.1), (0, 3), (0, 1))
    f.axes((0, 1, 2, 3), (0, 1), fy=lambda v: "all" if v else "0")
    f.curve(lambda t: np.exp(-t), color=GLOW, width=1.8)
    c.segment(f.at(1, 0), f.at(1, math.exp(-1)), color=GREY, width=0.9)
    c.segment(f.at(0, math.exp(-1)), f.at(1, math.exp(-1)), color=GREY, width=0.9)
    f.text(1.15, 0.52, "37 percent left", pos="right")
    words(c, x + W / 2, y + 0.25, r"time in lifetimes, $\tau=1/k$")

    x, y = frame(c, 2, "A chain")
    a, b, r = x + 2.2, y + 2.15, 0.85
    c.path([(a + r * math.cos(t), b + r * math.sin(t)) for t in np.linspace(2.9, -2.9, 60)], color=DONE, width=2.2, arrow="->")
    words(c, a, b + 0.2, "many")
    words(c, a, b - 0.22, "turns")
    way(c, (x + 0.2, b + 0.95), (a - 0.85, b + 0.45), color=SHINE, width=1.8)
    words(c, x + 0.2, b + 1.2, "one start", pos="right", color=SHINE)
    way(c, (a + 0.85, b - 0.45), (x + 4.1, b - 0.95), color=GREY, width=1.6)
    words(c, x + 4.15, b - 1.2, "an end", pos="left", color=GREY)
    words(c, x + W / 2, y + 0.3, "turns for each start")

    x, y = frame(c, 3, "A cage")
    a, b = x + W / 2, y + 2.4
    for k in range(9):
        t = 2 * math.pi * k / 9 + 0.2
        c.circle((a + 1.05 * math.cos(t), b + 1.05 * math.sin(t)), 0.32, fill=tint(GLOW, 0.8), color=tint(GLOW, 0.3), width=0.8)
    for s in (-1, 1):
        c.circle((a + 0.3 * s, b), 0.24, fill=tint(DONE, 0.4), color=DONE, width=1.0)
    way(c, (a + 0.62, b), (a + 0.95, b), color=DONE, width=1.4)
    way(c, (a - 0.62, b), (a - 0.95, b), color=DONE, width=1.4)
    words(c, a, y + 0.75, "the neighbours hold the pair;")
    words(c, a, y + 0.32, "some of the pairs join again")

    x, y = frame(c, 4, "A shadow")
    x0, x1, y0, y1 = x + 1.0, x + 3.3, y + 1.4, y + 3.3
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="#ffffff", color=INK, width=0.9)
    rng = np.random.default_rng(5)
    for i in range(6):
        for j in range(4):
            c.circle((x0 + 0.23 + 0.37 * i + 0.05 * rng.uniform(-1, 1), y0 + 0.25 + 0.46 * j + 0.08 * rng.uniform(-1, 1)), 0.09, fill=INK, color=None)
    for j in range(4):
        v = y0 + 0.25 + 0.46 * j
        way(c, (x + 0.2, v), (x + 0.9, v), color=SHINE, width=2.4)
        way(c, (x + 3.4, v), (x + 4.1, v), color=SHINE, width=0.9)
    words(c, x + W / 2, y + 0.9, r"$I = I_0\,\mathrm{e}^{-n\sigma l}$")
    words(c, x + W / 2, y + 0.35, r"$\sigma$: the shadow of one")

    x, y = frame(c, 5, "Frozen nuclei")
    f = Plot(c, (x + 0.45, y + 0.95, x + 4.1, y + 3.75), (0, 1), (0, 1))
    f.axes(left=False, bottom=False)
    c.arrow((x + 0.35, y + 0.9), (x + 0.35, y + 3.6), color=INK, width=0.8)
    c.arrow((x + 0.35, y + 0.9), (x + 4.1, y + 0.9), color=INK, width=0.8)
    for x0, y0, ink in ((0.48, 0.05, INK), (0.66, 0.58, STAR)):
        u = np.linspace(x0 - 0.23, x0 + 0.23, 60)
        f.points(u, y0 + 7.0 * (u - x0) ** 2, color=ink, width=1.8)
    top = 0.58 + 7.0 * (0.48 - 0.66) ** 2
    c.arrow(f.at(0.48, 0.05), f.at(0.48, top), color=SHINE, width=2.0)
    words(c, x + W / 2, y + 0.55, "distance of two atoms")
    words(c, *f.at(0.45, 0.52), "straight up", pos="left")


