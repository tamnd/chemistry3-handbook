"""P10, One page of P4 and A1, fig:p10-one-page. A half-life, a stock, two ways out, a blank, two scatters, the smallest thing."""

from _p10_00 import BACK, DAUGHTER, FULL, GREY, INK, MOTHER, PALE, Plot, figure, left, math, np, page, rect, tint, way, words

H, W, T = 3.5, 4.3, 4.25
SIGNAL = 3.3                              # the smallest thing, in scatters of the blank, a chosen number a little above 3
assert math.hypot(3, 4) == 5 and [float(left(k, 1)) for k in range(4)] == [1, 0.5, 0.25, 0.125]


def frame(c, k, title):
    """The panel number k from the top left, and the lower left corner of its room."""
    x, y = 0.12 + (k % 3) * 4.48, 4.55 - (k // 3) * 4.45
    c.rounded_rect(x, y - 0.05, x + W, y + T, 0.12, color=PALE, width=0.9, fill="white", layer=BACK)
    words(c, x + 0.2, y + T - 0.32, rf"\textbf{{{k + 1}}}  {title}", pos="right", color=MOTHER)
    return x, y


def bell(x, m):
    return np.exp(-0.5 * (x - m) ** 2)


@figure("p10-00-one-page", size=(FULL, H), aspect="auto", kind="graph",
        alt="Six small panels. 1, the same share: a falling curve that goes from all to a half, a quarter and an eighth in equal times. 2, a stock: a box with an arrow in and an arrow out. "
            "3, two ways out: a stream that divides, three quarters go up and one quarter goes down. 4, the blank: a vessel with a sample and an empty one go through the same three steps. "
            "5, two scatters: a triangle with the sides 3, 4 and 5. 6, the smallest thing: two bell curves, the blank and a small signal that stands a little more than three widths to the right.")
def six(c):
    page(c, FULL, H)

    x, y = frame(c, 0, "The same share")
    f = Plot(c, (x + 0.75, y + 0.95, x + 3.95, y + 3.25), (0, 3.4), (0, 1))
    f.axes((0, 1, 2, 3), (0, 0.5, 1), fy=lambda v: {0: "0", 0.5: "half", 1: "all"}[v])
    f.curve(lambda t: left(t, 1), color=MOTHER, width=1.8)
    for k in range(1, 4):
        c.segment(f.at(k, 0), f.at(k, 0.5 ** k), color=GREY, width=0.8)
    f.dots(range(4), [0.5 ** k for k in range(4)], color=MOTHER, r=2.0)
    words(c, x + W / 2, y + 0.25, "time in half-lives")

    x, y = frame(c, 1, "Flow and stay")
    rect(c, x + 1.22, y + 1.45, x + 2.92, y + 2.75, color=MOTHER, fill=tint(MOTHER, 0.85))
    for i in range(4):
        for j in range(3):
            c.circle((x + 1.47 + 0.4 * i, y + 1.7 + 0.4 * j), 0.1, fill=MOTHER, color=None)
    way(c, (x + 0.2, y + 2.4), (x + 1.12, y + 2.4), color=INK, width=2.0)
    way(c, (x + 3.02, y + 1.8), (x + 4.1, y + 1.8), color=DAUGHTER, width=2.0)
    words(c, x + 0.62, y + 2.95, "flow in")
    words(c, x + 3.62, y + 1.42, "flow out", color=DAUGHTER)
    words(c, x + W / 2, y + 1.05, "each stays for a while")
    words(c, x + W / 2, y + 0.35, "stock = flow $\\times$ stay")

    x, y = frame(c, 2, "Two ways out")
    m = y + 2.05
    for side, w, ink, t in ((1, 0.75, MOTHER, "3 of 4"), (-1, 0.25, DAUGHTER, "1 of 4")):
        u = np.linspace(0, 1, 40)
        s = u * u * (3 - 2 * u)
        base = m + (0.125 if side > 0 else -0.375)
        mid = base + side * 0.7 * s
        px = x + 1.2 + 1.3 * u
        c.polygon([*zip(px, mid + w / 2, strict=True), *zip(px[::-1], mid[::-1] - w / 2, strict=True)], fill=tint(ink, 0.55), color=ink, width=0.8)
        words(c, x + 2.65, base + side * 0.7, t, pos="right", color=ink)
    rect(c, x + 0.25, m - 0.5, x + 1.2, m + 0.5, color=INK, fill=tint(INK, 0.85), width=0.8)
    words(c, x + 0.72, m, "all")
    words(c, x + W / 2, y + 0.35, "one half-life for both")

    x, y = frame(c, 3, "The blank walks along")
    for row, (full, t) in enumerate(((True, "sample"), (False, "blank"))):
        yy = y + 2.75 - 1.15 * row
        for k in range(3):
            xx = x + 0.55 + 1.3 * k
            rect(c, xx - 0.26, yy - 0.3, xx + 0.26, yy + 0.3, color=INK, fill=tint(MOTHER, 0.5) if full else "white")
            for q in range(k + 1):
                c.circle((xx - 0.14 + 0.14 * q, yy - 0.17), 0.055, fill=DAUGHTER, color=None)
            if k < 2:
                way(c, (xx + 0.36, yy), (xx + 0.94, yy), color=GREY, width=1.2)
        words(c, x + 0.3, yy + 0.52, t, pos="right", color=MOTHER if full else GREY)
    words(c, x + W / 2, y + 0.85, "the same steps, the same dust")
    words(c, x + W / 2, y + 0.35, "result = sample $-$ blank")

    x, y = frame(c, 4, "Squares add")
    a, b, s = x + 0.85, y + 1.25, 0.56
    c.polygon([(a, b), (a + 4 * s, b), (a + 4 * s, b + 3 * s)], fill=tint(MOTHER, 0.85), color=MOTHER, width=1.4)
    words(c, a + 2 * s, b - 0.28, "4")
    words(c, a + 4 * s + 0.25, b + 1.5 * s, "3")
    words(c, a + 2 * s - 0.2, b + 1.5 * s + 0.28, "5", color=DAUGHTER)
    words(c, x + W / 2, y + 0.35, "$3^2 + 4^2 = 5^2$")

    x, y = frame(c, 5, "The smallest thing")
    f = Plot(c, (x + 0.3, y + 1.35, x + 4.0, y + 2.85), (-3, 6.6), (0, 1.0))
    f.axes(left=False)
    for m, ink, t in ((0, GREY, "blank"), (SIGNAL, DAUGHTER, "a trace")):
        f.curve(lambda v, m=m: bell(v, m), color=ink, width=1.8)
        words(c, f.at(m, 1)[0], y + 3.15, t, color=ink)
    c.segment(f.at(0, 0), f.at(0, 1), color=GREY, width=0.8)
    c.segment(f.at(SIGNAL, 0), f.at(SIGNAL, 1), color=DAUGHTER, width=0.8)
    way(c, (f.at(0, 0)[0], y + 1.12), (f.at(SIGNAL, 0)[0], y + 1.12), color=INK, width=1.0)
    words(c, (f.at(0, 0)[0] + f.at(SIGNAL, 0)[0]) / 2, y + 0.82, "three widths")
    words(c, x + W / 2, y + 0.35, "below it, say ``less than''")
