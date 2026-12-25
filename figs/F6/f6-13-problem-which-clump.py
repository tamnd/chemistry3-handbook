"""F6, Chapter 13, fig:nmt-problem-clump. Four liquids, cold and warm: which one is a clump?"""

from _f6_13 import FULL, GREY, SLIP, WATER, bold, box, chain, figure, glass, math, page, places, rect, ring, say, smooth, tint, wander

WIDTH = 0.95 * FULL
FLAKES = [(0.2 + 0.42 * (i % 4) + 0.21 * (i // 4 % 2), 0.3 + 0.4 * (i // 4)) for i in range(12)]


def line(c, x, y, long, turn, phase):
    """A long chain that is nearly straight, with its middle at (x, y)."""
    pts = [((t / 24 - 0.5) * long, 0.09 * math.sin(0.8 * t + phase)) for t in range(25)]
    chain(c, [(x + u * math.cos(turn) - v * math.sin(turn), y + u * math.sin(turn) + v * math.cos(turn)) for u, v in pts], bead=0.045, every=2, width=1.4)


def fill(c, name, warm, x, y):
    """What swims in the glass: the frame is 2.4 wide and 1.7 high from (x, y) on."""
    if name == "P":
        chain(c, smooth(wander(44 if warm else 33, (x + 0.1, y + 0.12, x + 2.25, y + 1.6), 40, 0.21), 2), bead=0.05, every=2, width=1.4)
    elif name in "QS":
        spots = [(x + 0.35 + u, y + 0.1 + v) for u, v in FLAKES] if name == "Q" and not warm else places(7 + warm + (name == "S") * 2, (x + 0.2, y + 0.2, x + 2.2, y + 1.55), 12, 0.42)
        for i, p in enumerate(spots):
            ring(c, *p, 0.13, turn=0.9 * i, bead=0.05)
    elif warm:
        for u, v, turn in ((0.62, 0.45, 0.5), (1.75, 0.35, -0.2), (0.55, 1.2, -0.45), (1.25, 0.85, 1.2), (1.95, 1.15, 0.9), (1.3, 1.5, 0.05)):
            line(c, x + u, y + v, 1.0, turn, 3 * u)
    else:
        for u, v, turn in ((0.65, 0.5, 0.3), (1.7, 1.15, -0.25)):
            for i in (-1, 0, 1):
                line(c, x + u - 0.2 * i * math.sin(turn), y + v + 0.2 * i * math.cos(turn), 1.0, turn, 0)


@figure("f6-13-problem-which-clump", size=(WIDTH, 2.75), aspect="auto", kind="story",
        alt="Four liquids P, Q, R and S, each in a cold glass and in a warm one. P: one long tangled chain, cold and warm. Q: cold a dense crowd of twelve small rings, warm twelve rings far apart. R: cold two bundles of three long chains, warm "
            "six separate chains. S: twelve separate small rings, cold and warm.")
def liquids(c):
    page(c, WIDTH, 2.75)
    for k, name in enumerate("PQRS"):
        x, y = 0.1 + 6.5 * (k % 2), 3.55 - 3.4 * (k // 2)
        box(c, x, y, x + 6.2, y + 3.25, GREY, "white", 0.7)
        say(c, x + 0.35, y + 1.5, bold(name), size="large")
        for warm in (False, True):
            u = x + 0.75 + 2.7 * warm
            rect(c, u, y + 0.25, u + 2.45, y + 2.35, None, tint(SLIP, 0.88) if warm else WATER, 0)
            c.path([(u, y + 2.6), (u, y + 0.25), (u + 2.45, y + 0.25), (u + 2.45, y + 2.6)], color=GREY, width=1.4)
            fill(c, name, warm, u, y + 0.4)
            say(c, u + 1.22, y + 2.9, "warm" if warm else "cold", color=SLIP if warm else GREY)
