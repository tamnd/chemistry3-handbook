"""P4, Chapter 8, fig:pas-roll-over-the-pass. The still picture of interactive/roll-over-the-pass: the surface in three dimensions."""

from _p4_08 import FILL, FULL, INK, LAND, PASS, SMALL, TOP, TOP_AT, WAY, WAY_A, WAY_B, WAY_E, WAY_S, energy, math, mix, np, page, text

from chb.figlib import figure

W, H = 0.9 * FULL, 3.1
LO, HI, STEP, CUT = 64, 184, 4, 110
TURN, TILT = math.radians(45), math.radians(26)


def place(a, b, e):
    """A point of the model on the page, and its distance from the eye. The eye looks from the corner where both distances are short."""
    u, v, z = (a - 124) / 60, (b - 124) / 60, min(e, CUT) / 52
    x = (u - v) * math.cos(TURN)
    y = (u + v) * math.sin(TURN)
    return (6.0 + 3.6 * x, 2.1 + 1.95 * (y * math.sin(TILT) + z * math.cos(TILT))), y * math.cos(TILT) - z * math.sin(TILT)


def edge(big):
    """The front edge of the model: 6 pm in front of the best way."""
    k = WAY_S <= 0
    return float(np.interp(big, WAY_A[k][::-1], WAY_B[k][::-1])) - 6


def cut(a, b):
    """A point in front of the edge moves back to it, along the diagonal of the map."""
    while max(a, b) < TOP_AT - 6 or min(a, b) < edge(max(a, b)):
        a, b = a + 0.5, b + 0.5
    return a, b


def shade(e):
    k = min(e, CUT) / CUT
    return mix("#BFE3CC", "#E9DCC3", min(1, 1.6 * k)) if k < 0.62 else mix("#E9DCC3", "#C4A974", (k - 0.62) / 0.38)


@figure("p4-08-roll-over-the-pass", size=(W, H), kind="three-views",
        alt="A model of the surface in three dimensions, seen from the corner where both distances are short. Two valleys come from the left and the right and meet at a low saddle in the middle. Behind "
            "it rises a high plain, cut off flat. A green way runs from one valley over the saddle to the other.")
def roll(c):
    page(c, W, H)
    grid = np.arange(LO, HI + 1, STEP)
    at = {(a, b): cut(float(a), float(b)) for a in grid for b in grid}
    z = {k: energy(*v) for k, v in at.items()}
    quads = []
    for a in grid[:-1]:
        for b in grid[:-1]:
            corners = ((a, b), (a + STEP, b), (a + STEP, b + STEP), (a, b + STEP))
            if all(at[p] != p for p in corners):
                continue
            q = [place(*at[p], z[p]) for p in corners]
            quads.append((sum(d for _, d in q), [p for p, _ in q], sum(z[p] for p in corners) / 4))
    for _, pts, e in sorted(quads, key=lambda t: -t[0]):
        c.path(pts, closed=True, color=mix(shade(e), LAND, 0.35), fill=shade(e), width=0.25, layer=FILL)
    on = (WAY_A < HI) & (WAY_B < HI)
    c.path([place(a, b, e)[0] for a, b, e in zip(WAY_A[on], WAY_B[on], WAY_E[on], strict=True)], color=WAY, width=2.2)
    top = place(TOP_AT, TOP_AT, TOP)[0]
    c.circle(top, 0.13, n=30, color=PASS, fill="white", width=1.5)
    c.arrow((6.0, 1.0), (top[0], top[1] - 0.18), color=PASS, width=1.0)
    text(c, 6.0, 0.95, "the pass", PASS, "below", gap=0)
    text(c, 11.0, 1.45, "start", INK)
    text(c, 1.0, 1.45, "end", INK)
    text(c, 1.5, 7.2, "the plain, cut off", INK, size=SMALL)
