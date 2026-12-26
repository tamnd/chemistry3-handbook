"""A3, Chapter 2: the opening, the rain on two roofs, the root of a count, and the picture in the dark."""

from _a3_02 import (
    ANALYTE,
    DISTURB,
    FINE,
    FULL,
    GREY,
    INK,
    Plot,
    card,
    drops,
    figure,
    model,
    np,
    page,
    rain,
    rect,
    tint,
    white,
    words,
)


@figure("a3-02-opening-last-digit", size=(FULL, 2.4), kind="graph",
        alt="A record of 200 seconds. The reading lies near 0.513 and jumps up and down by about 0.0005 the whole time, without a direction. Beside it stands the display of the instrument with 0.5127 in large digits, and above and below it, pale, 0.5131 and 0.5122.")
def opening(c):
    page(c, FULL, 2.4)
    p = Plot(c, (1.75, 1.2, 9.6, 5.3), (0, 200), (0.510, 0.516))
    p.axes(range(0, 201, 50), (0.510, 0.512, 0.514, 0.516), "time, s", "reading", fy="{:.3f}")
    y = 0.5127 + white(7, 200, 0.0005)
    p.points(range(200), y, ANALYTE, 0.8)
    card(c, 10.2, 2.35, 13.2, 3.75, INK, tint(ANALYTE, 0.9), 1.4)
    words(c, 11.7, 3.05, r"\textbf{0.5127}", size="Large")
    words(c, 11.7, 4.25, "0.5131", GREY)
    words(c, 11.7, 1.85, "0.5122", GREY)
    model(c, 13.2, 5.6)


@figure("a3-02-look-here-first", size=(FULL, 2.3), kind="graph",
        alt="Two errors against the number of readings. A blue line falls, first steeply and then slowly. An orange broken line rises, first slowly and then steeply. They cross in the middle. No numbers stand on the axes.")
def look(c):
    page(c, FULL, 2.3)
    p = Plot(c, (1.0, 0.9, 13.0, 5.3), (1, 100), (0, 0.75), logx=True)
    p.axes((), (), "more readings", "size of the error")
    n = np.geomspace(1, 100, 200)
    p.points(n, 0.5 / np.sqrt(n), ANALYTE, 2.2)
    m = n[n < 74]
    p.points(m, 0.01 * m, DISTURB, 2.2, "dashed")
    p.text(1.6, 0.52, "one error falls", ANALYTE, pos="right")
    p.text(48, 0.62, "one error grows", DISTURB, pos="left")
    p.text(10.5, 0.36, r"\textbf{Where would you stop?}")
    model(c, 13.2, 5.6)


@figure("a3-02-rain-on-two-roofs", size=(FULL, 2.5), kind="drawing",
        alt="Two equal squares side by side, each a roof from above. Blue dots, the drops of one minute, lie on them at places of chance, with bare patches and with crowds. Below the left one stands 97 drops, below the right one 108 drops.")
def roofs(c):
    page(c, FULL, 2.5)
    for x0, count, seed in ((1.4, 97, 3), (7.3, 108, 12)):
        rect(c, x0, 0.95, x0 + 4.8, 5.75, tint(GREY, 0.93), INK, 1.2)
        drops(c, (x0, 0.95, x0 + 4.8, 5.75), count, seed, r=0.07)
        words(c, x0 + 2.4, 0.5, rf"\textbf{{{count} drops}}")


@figure("a3-02-counts-as-bars", size=(FULL, 2.7), kind="graph",
        alt="Bars for a thousand minutes with a mean of 100 drops. The bars reach from about 70 to 135. The highest ones, about 40 minutes, stand near 100. The bars from 90 to 110 are dark, and they hold about two of three minutes.")
def bars(c):
    page(c, FULL, 2.7)
    n = rain(28, 100, 1000)
    assert abs(n.mean() - 100) < 0.5 and abs(n.std(ddof=1) - 10) < 0.1 and n.min() >= 65 and n.max() <= 139, (n.mean(), n.std(ddof=1), n.min(), n.max())
    inside = int(((n >= 90) & (n <= 110)).sum())
    assert 670 < inside < 730, inside
    p = Plot(c, (1.4, 1.25, 13.0, 6.0), (64.5, 139.5), (0, 60))
    p.axes(range(70, 140, 10), (0, 20, 40, 60), "drops in one minute", "minutes with this count", grid=True)
    for k in range(65, 140):
        h = int((n == k).sum())
        if h:
            (a, y0), (b, y1) = p.at(k - 0.42, 0), p.at(k + 0.42, h)
            rect(c, a, y0, b, y1, ANALYTE if 90 <= k <= 110 else tint(ANALYTE, 0.6), None)
    p.upright(100, 0, 54, INK, 1.0)
    p.text(100, 57, "mean 100")
    (a, v), (b, _) = p.at(90, 50), p.at(110, 50)
    c.arrow((b - 0.02, v), (a, v), color=INK, width=0.9)
    c.arrow((a + 0.02, v), (b, v), color=INK, width=0.9)
    p.text(111, 50, "10 to each side", pos="right")
    p.text(122, 34, f"dark: {inside} of 1000 minutes", ANALYTE, size=FINE)


@figure("a3-02-noise-against-count", size=(FULL, 2.7), kind="graph",
        alt="The share of the trembling in percent, from 100 down to 0.01, against the count from 1 to 100 million, both axes in powers of ten. A straight line falls. Dots stand at 100 counts with 10 percent, at 10,000 with 1 percent and at a million with 0.1 percent.")
def share(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.6, 1.25, 12.9, 6.0), (1, 1e8), (0.01, 100), logx=True, logy=True)
    said = {100: "100", 10: "10", 1: "1", 0.1: "0.1", 0.01: "0.01"}
    p.axes([10.0**k for k in range(0, 9, 2)], [100, 10, 1, 0.1, 0.01], "photons in one reading", r"trembling, \%", fy=lambda v: said[round(v, 3)], grid=True)
    p.points([1, 1e8], [100, 0.01], ANALYTE, 2.2)
    for n, t in ((1e2, r"100 photons: 10 \%"), (1e4, r"10,000 photons: 1 \%"), (1e6, r"a million: 0.1 \%")):
        p.dots([n], [100 / n**0.5], 3.2, ANALYTE)
        u, v = p.at(n, 100 / n**0.5)
        words(c, u + 0.25, v + 0.27, t, pos="right")


def scene(u, w):
    """How bright a cup on a table is at the place (u, w), both from 0 to 1. The brightest places have 1."""
    if 0.62 < u < 0.82 and 0.30 < w < 0.62 and not (0.67 < u < 0.76 and 0.38 < w < 0.54):
        return 0.77
    if 0.22 < u < 0.66 and 0.18 < w < 0.72:
        return 0.36 if w > 0.64 else 1.0 - 0.75 * (u - 0.22) / 0.44
    return 0.32 if w < 0.18 else 0.10


@figure("a3-02-picture-in-the-dark", size=(FULL, 2.1), kind="drawing",
        alt="The same picture of a cup on a table, three times. With 5 photons in the brightest points it is a storm of grains, and the cup is hard to see. With 100 photons the cup is clear, and its light side is spotted. With 10,000 photons it is even.")
def dark(c):
    page(c, FULL, 2.1)
    k, side = 34, 4.0
    for j, (n, said) in enumerate(((5, "5 photons"), (100, "100 photons"), (10_000, "10,000 photons"))):
        x0, y0, cell = 0.35 + 4.45 * j, 0.95, side / k
        light = np.array([[scene((a + 0.5) / k, (b + 0.5) / k) for a in range(k)] for b in range(k)])
        seen = np.clip(np.round(rain(40 + j, n * light, (k, k)) / n * 30), 0, 34) / 34
        for b in range(k):
            a = 0
            while a < k:
                e = a
                while e + 1 < k and seen[b, e + 1] == seen[b, a]:
                    e += 1
                g = round(20 + 225 * float(seen[b, a]) ** 0.6)
                rect(c, x0 + a * cell, y0 + b * cell, x0 + (e + 1) * cell + 0.012, y0 + (b + 1) * cell + 0.012, f"#{g:02X}{g:02X}{g:02X}")
                a = e + 1
        words(c, x0 + side / 2, 0.45, said)


@figure("a3-02-three-views-noise", size=(FULL, 2.7), kind="three-views",
        alt="Three panels. What you see: the dial of a meter with a needle and pale copies of the needle to its left and right. What the photons do: dots on a line of time at places of chance, some close together and some far apart, with 7 in one second, 4 in the next and 9 in the third. What we write: s is the root of N, and the share is one over the root of N.")
def views(c):
    page(c, FULL, 2.7)
    for x0, said in ((0.1, "What you see"), (4.6, "What the photons do"), (9.1, "What we write")):
        words(c, x0 + 2.13, 6.5, rf"\textbf{{{said}}}")
        card(c, x0, 0.3, x0 + 4.25, 6.1)
    x, y, r = 2.23, 1.75, 2.35
    c.path([(x + r * np.cos(np.radians(a)), y + r * np.sin(np.radians(a))) for a in range(30, 151, 3)], color=INK, width=1.2)
    for a in range(30, 151, 15):
        d = (np.cos(np.radians(a)), np.sin(np.radians(a)))
        c.segment((x + r * d[0], y + r * d[1]), (x + (r + 0.18) * d[0], y + (r + 0.18) * d[1]), color=INK, width=0.9)
    for a, ink, w in ((84, tint(ANALYTE, 0.65), 1.4), (78, tint(ANALYTE, 0.5), 1.4), (63, tint(ANALYTE, 0.5), 1.4), (58, tint(ANALYTE, 0.65), 1.4), (71, ANALYTE, 2.4)):
        c.segment((x, y), (x + (r - 0.15) * np.cos(np.radians(a)), y + (r - 0.15) * np.sin(np.radians(a))), color=ink, width=w)
    c.circle((x, y), 0.15, fill=INK, color=INK)
    words(c, x, 0.95, "the needle never rests")
    rng = np.random.default_rng(5)
    for j, n in enumerate((7, 4, 9)):
        v = 5.1 - 1.45 * j
        c.segment((4.95, v), (8.5, v), color=GREY, width=0.8)
        for e in (4.95, 8.5):
            c.segment((e, v - 0.16), (e, v + 0.16), color=GREY, width=0.8)
        for u in rng.uniform(5.05, 8.4, n):
            c.circle((float(u), v), 0.09, fill=ANALYTE, color="white", width=0.4)
        words(c, 6.72, v - 0.45, f"second {j + 1}: {n} photons", size=FINE)
    words(c, 6.72, 0.8, "They come when they like.")
    words(c, 11.23, 4.7, r"$s = \sqrt{N}$", size="Large")
    words(c, 11.23, 3.2, r"$\dfrac{s}{N} = \dfrac{1}{\sqrt{N}}$", size="large")
    words(c, 11.23, 1.7, r"100 photons: 10 \%")
    words(c, 11.23, 1.1, r"10,000 photons: 1 \%")


@figure("a3-02-check-how-much-light", size=(FULL, 2.8), kind="graph",
        alt="Three records on one scale from 60 to 140 percent. A trembles most, by about 10 percent to each side. B trembles by about 3 percent. C is nearly a level line and trembles by about 1 percent.")
def check(c):
    page(c, FULL, 2.8)
    for j, (name, n) in enumerate((("A", 100), ("B", 1000), ("C", 10_000))):
        x0 = 1.5 + 4.05 * j
        p = Plot(c, (x0, 1.25, x0 + 3.6, 5.9), (0, 60), (60, 140))
        p.axes((0, 30, 60), (60, 80, 100, 120, 140) if j == 0 else (), "time, s", r"percent of the mean" if j == 0 else "", left=j == 0, grid=True)
        for y in (80, 100, 120, 140) if j else ():
            p.level(y, color=tint(GREY, 0.78), width=0.4, dash="solid")
        y = 100 * rain(60 + j, n, 61) / n
        assert abs(y.std() * n**0.5 / 100 - 1) < 0.15, (name, y.std())
        p.points(range(61), y, ANALYTE, 1.0)
        p.text(4, 134, rf"\textbf{{{name}}}",)
