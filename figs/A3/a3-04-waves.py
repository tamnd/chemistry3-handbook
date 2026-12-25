"""A3, Chapter 4, Section 1: the film under a lens, two waves in step, the orders of two colours, and many slits."""

from _a3_04 import (
    ANALYTE,
    BACK,
    DISTURB,
    FULL,
    GREY,
    INK,
    NARROW,
    PART,
    RIGHT,
    WRONG,
    Plot,
    angle,
    figure,
    film,
    math,
    np,
    page,
    rect,
    tint,
    visible,
    way,
    words,
)

SELECT = PART["selector"]


@figure("a3-04-film-under-a-lens", size=(NARROW, 2.6), kind="drawing",
        alt="A strip of the film with 19 equal slits. From the middle of one slit to the middle of the next one there are 2 micrometres. Under the film lies a bacterium of 2 micrometres, as long as this distance. Beside it is the edge of a hair, 70 micrometres thick, of which only a part fits into the picture. A bar shows 10 micrometres.")
def under(c):
    page(c, NARROW, 2.6)
    k = 0.3                                # centimetres on the page for one micrometre
    d, x0 = 2 * k, 0.45
    rect(c, x0, 3.5, x0 + 19 * d, 5.4, tint(SELECT, 0.55))
    for i in range(19):
        m = x0 + (i + 0.5) * d
        rect(c, m - 0.13, 3.5, m + 0.13, 5.4, "white")
    a, b = x0 + 1.5 * d, x0 + 2.5 * d
    for u in (a, b):
        c.segment((u, 5.4), (u, 5.85), color=INK, width=0.7)
    c.arrow((a - 0.45, 5.7), (a, 5.7), width=0.8)
    c.arrow((b + 0.45, 5.7), (b, 5.7), width=0.8)
    words(c, b + 0.6, 5.7, "2 µm, or 2,000 nm, from slit to slit", pos="right")
    c.rounded_rect(a, 2.45, b, 2.45 + 0.8 * k, 0.12, color=RIGHT, width=1.2, fill=tint(RIGHT, 0.7))
    words(c, b + 0.25, 2.57, "a bacterium, 2 µm long", RIGHT, pos="right")
    r, mx = 35 * k, 6.6 + 35 * k            # the hair: only the left part of its round section
    ys = np.linspace(0.35, 3.05, 60)
    left = [(mx - math.sqrt(r * r - (y - 1.7) ** 2), y) for y in ys]
    c.polygon([*left, (12.0, 3.05), (12.0, 0.35)], fill=tint(DISTURB, 0.8), color=None, layer=BACK)
    c.path(left, color=DISTURB, width=1.6)
    words(c, 9.4, 1.95, "a part of a hair,", DISTURB)
    words(c, 9.4, 1.5, "70 µm thick", DISTURB)
    c.segment((x0 + 0.6, 1.0), (x0 + 0.6 + 10 * k, 1.0), color=INK, width=2.4)
    words(c, x0 + 0.6 + 5 * k, 0.65, "10 µm")


@figure("a3-04-two-slits-in-step", size=(NARROW, 2.9), kind="drawing",
        alt="Two panels, each with a wall with two slits and a wave from each slit in one direction. On the left the lower way is one whole wavelength longer, hills stand beside hills, and the light is bright. On the right the direction is flatter, the lower way is half a wavelength longer, hills stand beside valleys, and it is dark.")
def step(c):
    page(c, NARROW, 2.9)
    d, lam = 2.2, 1.0
    for x, extra, head, end, ink in ((0.95, 1.0, "one whole wavelength more", "in step: bright", RIGHT), (7.05, 0.5, "half a wavelength more", "against each other: dark", WRONG)):
        t = math.asin(extra * lam / d)
        u, n = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
        low, up = (x, 2.0), (x, 2.0 + d)
        for a, b in ((1.35, low[1] - 0.14), (low[1] + 0.14, up[1] - 0.14), (up[1] + 0.14, 4.85)):
            c.segment((x, a), (x, b), color=SELECT, width=3.0)
        foot = (low[0] + extra * u[0], low[1] + extra * u[1])
        assert abs((foot[0] - up[0]) * u[0] + (foot[1] - up[1]) * u[1]) < 1e-9
        c.segment(up, foot, color=GREY, width=0.9, dash="dashed")
        far = 3.55
        for p in (up, low):
            long = far + (extra if p is low else 0)
            s = np.linspace(0, long, 260)
            h = 0.2 * np.sin(2 * math.pi * s / lam)
            c.path([(p[0] + a * u[0] + b * n[0], p[1] + a * u[1] + b * n[1]) for a, b in zip(s, h, strict=True)], color=ANALYTE, width=1.3)
            c.segment(p, (p[0] + (long + 0.3) * u[0], p[1] + (long + 0.3) * u[1]), color=GREY, width=0.5)
        c.segment(low, foot, color=DISTURB, width=3.2)
        s = 3.25                           # a hill of the upper wave, and what stands beside it in the lower one
        a = (up[0] + s * u[0] + 0.35 * n[0], up[1] + s * u[1] + 0.35 * n[1])
        b = (low[0] + (s + extra) * u[0] - 0.35 * n[0], low[1] + (s + extra) * u[1] - 0.35 * n[1])
        c.segment(a, b, color=ink, width=1.0, dash="dashed")
        c.segment((x - 0.35, low[1]), (x - 0.35, up[1]), color=INK, width=0.7, arrow="<->")
        words(c, x - 0.6, low[1] + d / 2, "$d$")
        words(c, x - 0.3, 0.85, head, DISTURB, pos="right")
        words(c, x - 0.3, 0.4, end, ink, pos="right")
    words(c, 5.0, 7.0, "one colour, two directions", GREY)


@figure("a3-04-orders-of-blue-and-red", size=(FULL, 2.75), kind="drawing",
        alt="Two fans of rays behind a film. Blue light of 450 nanometres has four orders, at 13.0, 26.7, 42.5 and 64.2 degrees. Red light of 650 nanometres has three orders, at 19.0, 40.5 and 77.2 degrees. In both fans the order zero goes straight on.")
def fans(c):
    page(c, FULL, 2.75)
    for x, nm, head in ((1.1, 450, "blue, 450 nm"), (8.0, 650, "red, 650 nm")):
        p, ink = (x, 0.95), visible(nm)
        film(c, x, 0.45, 5.6)
        c.arrow((x - 0.95, 0.95), (x - 0.1, 0.95), color=ink, width=1.6)
        c.arrow(p, way(p, 0, 4.0), color=ink, width=1.6)
        words(c, x + 4.2, 0.95, "0", ink, pos="right")
        for m in range(1, int(2000 / nm) + 1):
            t = angle(nm, m)
            c.arrow(p, way(p, t, 4.0), color=ink, width=1.6)
            q = way(p, t, 4.25)
            words(c, q[0], q[1] + (0.12 if t > 60 else 0.0), rf"\textbf{{{m}}}\enspace {t:.1f}°", ink, pos="right" if t < 60 else "above" if t > 70 else "right")
        words(c, x + 1.6, 6.45, head, ink, pos="right")


@figure("a3-04-check-count-the-orders", size=(NARROW, 2.75), kind="drawing",
        alt="A film and the straight way behind it. Four rays leave the film. Read from the scale of degrees, ray A goes at 19 degrees, B at 41, C at 62 and D at 82.")
def count(c):
    page(c, NARROW, 2.75)
    p, r, true = (3.4, 0.7), 4.7, [angle(550, m, 1e6 / 600) for m in (1, 2, 3)]
    assert [round(t, 1) for t in true] == [19.3, 41.3, 81.9]
    ink = visible(550)
    film(c, 3.4, 0.35, 6.3)
    c.arrow((2.0, 0.7), (3.3, 0.7), color=ink, width=1.6)
    words(c, 1.85, 0.7, "550 nm", ink, pos="left")
    words(c, 3.15, 3.4, "600 slits in 1 mm", SELECT, pos="left")
    c.arrow(p, way(p, 0, r), color=ink, width=1.6)
    c.arc(p, 3.0, 0, 90, color=GREY, width=0.7)
    for t in range(0, 91, 5):
        c.segment(way(p, t, 3.0), way(p, t, 3.16 if t % 10 else 3.24), color=GREY, width=0.7)
    for t in (10, 30, 50, 70):
        q = way(p, t, 3.55)
        words(c, *q, f"{t}°", GREY)
    for name, t in zip("ABCD", (true[0], true[1], 62.0, true[2]), strict=True):
        c.arrow(p, way(p, t, r), color=ink, width=1.6)
        words(c, *way(p, t, r + 0.32), rf"\textbf{{{name}}}")


def many(theta, n, nm=550.0, d=2000.0):
    """The brightness behind n narrow slits, with 1 at its highest point."""
    half = math.pi * d * np.sin(np.radians(theta)) / nm
    low = np.sin(half)
    flat = np.abs(low) < 1e-9
    return np.where(flat, 1.0, (np.sin(n * half) / (n * np.where(flat, 1.0, low))) ** 2)


@figure("a3-04-one-colour-one-angle", size=(FULL, 3.1), kind="graph",
        alt="Three curves of brightness against direction, from minus 5 to 40 degrees. All have their high points at 0, 16.0 and 33.4 degrees. With 2 slits the hills are as broad as the valleys. With 5 slits they are narrower, with small hills between them. With 50 slits they are thin lines.")
def sharp(c):
    page(c, FULL, 3.1)
    first, second = angle(550), angle(550, 2)
    assert (round(first, 1), round(second, 1)) == (16.0, 33.4)
    for k, n in enumerate((2, 5, 50)):
        y = 5.55 - 2.15 * k
        p = Plot(c, (1.9, y, 13.0, y + 1.7), (-5, 40), (0, 1.02))
        edge = [t + s * w for t in (0, first, second) for w in np.linspace(0, 4, 160) for s in (-1, 1)] if n > 9 else []
        t = np.unique(np.array([*np.linspace(-5, 40, 500), *edge]))
        p.points(t, many(t, n), visible(550), 1.4)
        p.axes(range(0, 41, 10) if k == 2 else (), (), "", "")
        words(c, 1.75, y + 0.85, f"{n} slits", pos="left")
        for m, a in enumerate((0, first, second)):
            if k == 0:
                words(c, p.u(a), y + 1.95, f"order {m}", GREY)
    words(c, 7.4, 0.2, "direction, degrees")


@figure("a3-04-slits-by-the-dozen", size=(FULL, 2.9), kind="graph",
        alt="Four curves near the first order of green light at 16 degrees, with 2, 4, 10 and 30 slits. The hill gets narrower each time the number of slits grows, and its middle stays at 16 degrees.")
def dozen(c):
    page(c, FULL, 2.9)
    for k, n in enumerate((2, 4, 10, 30)):
        x, y = 0.6 + 6.65 * (k % 2), 4.25 - 3.3 * (k // 2)
        p = Plot(c, (x, y, x + 5.9, y + 2.35), (8, 24), (0, 1.02))
        t = np.linspace(8, 24, 500)
        p.points(t, many(t, n), visible(550), 1.5)
        p.axes((8, 12, 16, 20, 24), (), "direction, degrees" if k > 1 else "", "")
        words(c, x + 0.1, y + 2.1, f"{n} slits", pos="right")
