"""Q1, Chapter 10, fig:ion-fast-and-slow. A fly between two oxen, and one shake of the protons beside 100 turns of the electron."""

from _q1_10 import FULL, GREY, INK, ION, SQUARE, figure, frame, math, np, page, text, tint

H = 3.0
STEP = 2192.0                                                     # cm-1, the first step of the shaking (data folder)
SHAKE = 1 / (STEP * 2.99792458e10)                                # s
TURN = 2 * math.pi * 2.4188843e-17                                # s, once round a proton at one bohr
assert round(float(ION.table("shaking")[0]["first_step_per_cm"])) == STEP and round(SHAKE / TURN) == 100 and round(SHAKE * 1e15, 1) == 15.2


def ox(c, x, y, way):
    """An ox that looks to the side `way`, its feet at height y."""
    s, brown = way, "#C8A27A"
    P = lambda a, b: (x + s * a, y + b)
    for a in (-0.85, -0.6, 0.55, 0.8):
        c.path([P(a - 0.09, 0), P(a + 0.09, 0), P(a + 0.1, 0.75), P(a - 0.1, 0.75)], closed=True, color=INK, width=0.7, fill=brown)
    c.path([P(-1.05, 0.62), P(0.95, 0.62), P(1.2, 1.0), P(1.12, 1.62), P(0.7, 1.72), P(-0.9, 1.6), P(-1.15, 1.35)], closed=True, color=INK, width=0.9, fill=brown)
    c.path([P(1.0, 1.72), P(1.55, 1.8), P(1.98, 1.36), P(1.86, 1.12), P(1.5, 1.14), P(1.1, 1.05)], closed=True, color=INK, width=0.9, fill=brown)
    for a in (0.0, 0.16):
        c.path([P(1.28 + a, 1.74), P(1.26 + a, 1.98), P(1.4 + a, 2.12)], color=INK, width=1.4)
    c.circle(P(1.52, 1.52), 0.045, n=20, color=None, fill=INK)
    c.path([P(-1.12, 1.4), P(-1.32, 1.1), P(-1.28, 0.7)], color=INK, width=1.0)


@figure("q1-10-fast-and-slow", size=(FULL, H), kind="drawing",
        alt="Top: two brown oxen face each other on a road, and a small fly between them has a long tangled path. Bottom: over 15.2 femtoseconds the distance of the two protons goes through one slow swing, while a line under it has 100 narrow swings for the turns of the electron.")
def fast(c):
    page(c, FULL, H)
    c.segment((0.4, 4.35), (13.05, 4.35), color=GREY, width=0.8)
    ox(c, 2.4, 4.37, 1)
    ox(c, 11.05, 4.37, -1)
    t = np.linspace(0, 1, 900)
    x = 6.72 + 1.75 * np.sin(2 * math.pi * 5.3 * t) * (0.55 + 0.45 * np.cos(2 * math.pi * 3.1 * t))
    y = 5.85 + 1.15 * np.sin(2 * math.pi * 7.7 * t + 0.7) * (0.6 + 0.4 * np.sin(2 * math.pi * 2.3 * t))
    c.path(list(zip(x, y)), color=tint(SQUARE, 0.35), width=0.7)
    fx, fy = x[-1], y[-1]
    for s in (-1, 1):
        c.path([(fx, fy), (fx + s * 0.2, fy + 0.2), (fx + s * 0.08, fy + 0.26)], closed=True, color=INK, width=0.6, fill="white")
    c.circle((fx, fy), 0.09, n=24, color=None, fill=INK)
    x0, x1 = 3.1, 12.9
    f = frame(c, (0, 1), (-1, 1), (x0, 2.1, x1, 3.7))
    xs = np.linspace(0, 1, 121)
    c.path([f(u, 0.8 * math.sin(2 * math.pi * u)) for u in xs], color=INK, width=2.0)
    g = frame(c, (0, 1), (-1, 1), (x0, 1.0, x1, 1.6))
    xs = np.linspace(0, 1, 1601)
    c.path([g(u, 0.95 * math.sin(2 * math.pi * 100 * u)) for u in xs], color=SQUARE, width=0.5)
    for words, y in (("two protons", 3.1), ("one shake", 2.7), ("one electron", 1.5), ("100 turns", 1.1)):
        text(c, 0.35, y, words, INK if y > 2 else SQUARE, "right", gap=0)
    c.segment((x0, 0.62), (x1, 0.62), color=INK, width=0.6)
    for a in (x0, x1):
        c.segment((a, 0.52), (a, 0.72), color=INK, width=0.6)
    text(c, (x0 + x1) / 2, 0.55, r"$1.52\times10^{-14}$ s", pos="below", gap=1)
