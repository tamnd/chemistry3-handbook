"""P9, Chapter 6: from a slope to a rate constant, the walk of a partner, the limit of a liquid."""

from _p9_qch import (
    BACK,
    FULL,
    GREY,
    INK,
    KQ,
    KSV,
    PALE,
    PART,
    STAR,
    T0,
    WARM,
    Plot,
    ball,
    bold,
    dot,
    figure,
    math,
    np,
    page,
    part,
    ring,
    tint,
    words,
)

COLOURS = "real"
LIMIT = 8 * 8.314462618 * 298.15 / 3                       # divided by the viscosity in Pa s this is the limit in m3/(mol s)
WATER, HEXANE = 1000 * LIMIT / 8.90e-4, 1000 * LIMIT / 2.95e-4
assert abs(WATER / 7.4e9 - 1) < 0.01 and abs(HEXANE / 2.2e10 - 1) < 0.03 and abs(KSV - 100) < 0.5


@figure("p9-06-slope-is-a-product", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three rows. In each a violet bar shows how long the molecule lives and a red bar how quick the partner is, on scales of powers of ten. Row one: 200 nanoseconds and 5 times ten to the eighth. Row two: 20 nanoseconds and 5 times ten to the ninth. Row three: 1 nanosecond and ten to the eleventh, which lies beyond the limit of water. The slope is 100 litres per mole in all three.")
def product(c):
    """P9, Chapter 6, fig:qch-product. Invented numbers with one product."""
    page(c, FULL, 2.7)
    words(c, 0.1, 6.3, bold("it lives"), pos="right", color=STAR)
    words(c, 5.3, 6.3, bold("the partner comes with"), pos="right", color=PART)
    words(c, 13.3, 6.3, bold("slope"), pos="left")
    for k, (t, q, a, b) in enumerate(((200, 5e8, "200 ns", "$5 \\times 10^8$ L/(mol s)"), (20, 5e9, "20 ns", "$5 \\times 10^9$ L/(mol s)"), (1, 1e11, "1 ns", "$1 \\times 10^{11}$ L/(mol s)"))):
        assert abs(t * 1e-9 * q - 100) < 1e-9
        y = 4.75 - 1.7 * k
        for x0, long, hue in ((0.1, 1.5 * math.log10(t) + 0.7, STAR), (5.3, 1.9 * (math.log10(q) - 8) + 0.3, PART)):
            c.polygon([(x0, y - 0.25), (x0 + long, y - 0.25), (x0 + long, y + 0.25), (x0, y + 0.25)], fill=tint(hue, 0.5), color=hue, width=0.9)
        words(c, 0.1, y + 0.6, a, pos="right")
        words(c, 5.3, y + 0.6, b, pos="right")
        words(c, 13.3, y, "100 L/mol", pos="left")
        words(c, 4.75, y, "$\\times$")
        words(c, 11.55, y, "$=$")
    x = 5.3 + 1.9 * (math.log10(WATER) - 8) + 0.3
    c.segment((x, 0.75), (x, 5.05), color=INK, width=1.1, dash="dashed")
    words(c, x, 0.4, "limit in water")


@figure("p9-06-partner-on-its-way", size=(FULL, 3.4), aspect="auto", kind="particles",
        alt="A square field. In the middle stands an excited molecule with a dashed circle of 15 nanometres around it. Many small red squares stand in rows with some disorder, about 5.5 nanometres apart. From one of them near the edge of the circle a crooked line leads through the field, a simulated walk of 19.3 nanoseconds.")
def walk(c):
    """P9, Chapter 6, fig:qch-walk. A walk of 400 steps, seed 14. The steps in space have sqrt(6 D t) = 15.2 nm, and two of three directions are drawn."""
    page(c, FULL, 3.4)
    rng = np.random.default_rng(14)
    d, t, n = 2e-9, T0 * 1e-9, 400
    r = 1e9 * math.sqrt(6 * d * t)
    edge = 1e9 * (1 / (10 * 6.02214076e23)) ** (1 / 3)
    assert abs(r - 15.2) < 0.05 and abs(edge - 5.5) < 0.05
    mx, my, s = 4.3, 4.32, 0.195                             # cm for one nm
    for i in range(-4, 5):
        for j in range(-4, 5):
            u, v = edge * i + rng.normal(0, 0.9), edge * j + rng.normal(0, 0.9)
            if (i or j) and abs(u) < 20.5 and abs(v) < 20.5:
                part(c, mx + s * u, my + s * v, 0.09)
    c.path([(mx + s * r * math.cos(a), my + s * r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 121)], color=GREY, width=1.1, dash="dashed")
    step = 1e9 * math.sqrt(2 * d * t / n)
    w = np.cumsum(np.vstack([[0, 0], rng.normal(0, step, (n, 2))]), axis=0) + np.array([edge, -2 * edge])
    c.path([(mx + s * u, my + s * v) for u, v in w], color=PART, width=0.9)
    part(c, mx + s * w[0][0], my + s * w[0][1], 0.15)
    dot(c, mx + s * w[-1][0], my + s * w[-1][1], color=PART, r=0.12)
    ball(c, mx, my, 0.26, excited=True)
    x = 9.0
    for y, two in ((7.4, ("simulated walk", "of 19.3 ns")), (5.2, ("circle: 15 nm,", "as far as a partner", "typically comes")), (2.6, ("squares: 5.5 nm apart,", "10 mmol/L"))):
        for k, line in enumerate(two):
            words(c, x, y - 0.5 * k, bold(line) if k == 0 and y > 7 else line, pos="right", color=PART if y > 7 else INK)
    c.segment((x, 0.7), (x + 10 * s, 0.7), color=INK, width=1.6)
    words(c, x + 10 * s + 0.2, 0.7, "10 nm", pos="right")


@figure("p9-06-under-the-speed-limit", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="An axis of rate constants from ten to the eighth to ten to the twelfth. A grey bar from ten to the ninth to ten to the tenth is the usual range. Dots stand at 5.2 times ten to the ninth for chloride and quinine and at 3 times ten to the tenth for oxygen and pyrene. Dashed lines stand at 7.4 times ten to the ninth, the limit in water, and at 2.2 times ten to the tenth, the limit in hexane. The field above ten to the eleventh is marked: no collision comes here.")
def limit(c):
    """P9, Chapter 6, fig:qch-limit."""
    page(c, FULL, 2.4)

    def at(q):
        return 0.6 + 3.05 * (math.log10(q) - 8)

    y = 1.35
    c.polygon([(at(1e11), y), (at(1e12), y), (at(1e12), 3.5), (at(1e11), 3.5)], fill=tint(GREY, 0.88), color=None, layer=BACK)
    words(c, at(10**11.5), 2.8, "no meeting of small")
    words(c, at(10**11.5), 2.3, "neutral molecules")
    c.segment((at(1e8), y), (at(1e12), y), color=INK, width=1.2)
    for n in range(8, 13):
        c.segment((at(10.0**n), y - 0.14), (at(10.0**n), y), color=INK, width=1.0)
        words(c, at(10.0**n), y - 0.42, f"$10^{{{n}}}$")
    words(c, at(1e10), 0.35, "rate constant $k_\\mathrm{q}$, L/(mol s)")
    c.polygon([(at(1e9), 1.75), (at(1e10), 1.75), (at(1e10), 2.1), (at(1e9), 2.1)], fill=tint(PART, 0.75), color=PART, width=0.7)
    words(c, at(1e9) - 0.15, 1.92, "usual range", pos="left")
    for q, a, b, top, side in ((WATER, "limit in", "water", 4.75, "left"), (HEXANE, "limit in", "hexane", 4.75, "right")):
        c.segment((at(q), y), (at(q), top + 0.45), color=GREY, width=1.1, dash="dashed")
        s = -0.12 if side == "left" else 0.12
        words(c, at(q) + s, top + 0.25, f"{a} {b}", pos=side, color=GREY)
    for q, a, h, side in ((KQ, "chloride, quinine", 3.0, "left"), (3e10, "oxygen, pyrene", 3.9, "right")):
        dot(c, at(q), h, color=PART, r=0.13)
        words(c, at(q) + (-0.25 if side == "left" else 0.25), h, a, pos=side)


@figure("p9-06-check-faster-than-allowed", size=(0.9 * FULL, 2.6), aspect="auto", kind="graph",
        alt="Two lines of open rings that begin at 1. Dye A with a lifetime of 20 nanoseconds reaches 2 at 10 millimoles in a litre. Dye B with a lifetime of 2 nanoseconds reaches 3 at 10 millimoles in a litre.")
def faster(c):
    """P9, Chapter 6, fig:qch-check-faster. Invented: 100 and 200 L/mol."""
    page(c, 0.9 * FULL, 2.6)
    p = Plot(c, (1.3, 1.25, 8.6, 5.6), (0, 10.5), (0, 3.4))
    p.axes(range(0, 11, 2), range(4), "partner, mmol/L", "$F_0/F$")
    for v in (1, 2, 3):
        p.level(v, color=PALE, width=0.6, dash="solid")
    for k, name, t, hue in ((0.1, "dye A", "20 ns", INK), (0.2, "dye B", "2 ns", WARM)):
        p.curve(lambda u, k=k: 1 + k * u, color=hue, width=1.4)
        for u in (0, 2, 4, 6, 8, 10):
            ring(c, *p.at(u, 1 + k * u), color=hue)
        words(c, 8.9, p.at(0, 1 + 10.5 * k)[1], f"{bold(name)}, $\\tau_0$ = {t}", pos="right", color=hue)
