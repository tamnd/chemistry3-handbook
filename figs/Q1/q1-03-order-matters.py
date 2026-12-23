"""Q1, Chapter 3, fig:ope-order-matters. A book after two quarter turns, in the two orders. The turns are done with matrices."""

from _q1_03 import GREY, INK, KINETIC, PLUS, W95, math, np, page, text, tint

from chb.figlib import figure

H = 2.75
SIZE = np.array([1.35, 1.95, 0.42])                                # width (x, to the right), height of the page (y, away from the reader), thickness (z, up)
FACES = {"front": ((0, 0, 1), PLUS, 0.45), "back": ((0, 0, -1), PLUS, 0.6), "spine": ((-1, 0, 0), PLUS, 0.2), "edge": ((1, 0, 0), GREY, 0.9), "top": ((0, 1, 0), GREY, 0.8), "foot": ((0, -1, 0), GREY, 0.85)}
ABOUT_Y = np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])            # a quarter turn about the axis that points at the reader: the right side goes down
ABOUT_Z = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])            # a quarter turn about the upright axis, against the clock seen from above
assert not (ABOUT_Z @ ABOUT_Y == ABOUT_Y @ ABOUT_Z).all()
TILT, SIDE = math.radians(32), math.radians(24)                   # the view: from in front, from above and a little from the right


def seen(p):
    x, y, z = p
    u, v = x * math.cos(SIDE) + y * math.sin(SIDE), -x * math.sin(SIDE) + y * math.cos(SIDE)
    return np.array([u, v * math.sin(TILT) + z * math.cos(TILT)]), -v * math.cos(TILT) + z * math.sin(TILT)


def book(c, x, y, turn):
    for n, col, pale in FACES.values():
        n = np.array(n, float)
        if seen(turn @ n)[1] < 1e-9:
            continue
        a, b = (np.eye(3)[i] for i in range(3) if n[i] == 0)
        pts = [turn @ ((n + s * a + t * b) * SIZE / 2) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        c.path([(x, y) + seen(p)[0] for p in pts], closed=True, color=INK, fill=tint(col, pale), width=0.9)
    if seen(turn @ np.array([0, 0, 1.0]))[1] > 0:                  # the title and a line on the front cover
        for q in (((-0.38, 0.62), (0.38, 0.62)), ((-0.38, 0.4), (0.12, 0.4))):
            c.path([(x, y) + seen(turn @ np.array([u, v, SIZE[2] / 2]))[0] for u, v in q], color=INK, width=2.0)
    if seen(turn @ np.array([-1.0, 0, 0]))[1] > 0:                 # a short line on the spine
        c.path([(x, y) + seen(turn @ np.array([-SIZE[0] / 2, v, 0]))[0] for v in (0.3, 0.7)], color="white", width=2.0)


@figure("q1-03-order-matters", size=(W95, H), kind="drawing",
        alt="Two rows of three books. Each row begins with the same book, flat on the table with its cover up. In the upper row it is turned first about the axis that points at the reader and then about the upright axis. In the "
            "lower row the order is the other way round. At the end the two books lie differently.")
def order(c):
    page(c, W95, H)
    one = np.eye(3)
    for y, turns, names in ((5.05, (ABOUT_Y, ABOUT_Z), ("about the axis", "about the")), (1.65, (ABOUT_Z, ABOUT_Y), ("about the", "about the axis"))):
        at, now = [1.5, 6.4, 11.3], one
        book(c, at[0], y, now)
        for i, (t, w) in enumerate(zip(turns, names)):
            now = t @ now
            col = KINETIC if t is ABOUT_Y else PLUS
            a, b = at[i] + 1.45, at[i + 1] - 1.45
            c.arrow((a, y), (b, y), color=col, width=1.4)
            text(c, (a + b) / 2, y + 0.72, w, col)
            text(c, (a + b) / 2, y + 0.32, "towards you" if t is ABOUT_Y else "upright axis", col)
            book(c, at[i + 1], y, now)
    text(c, 6.4, 0.25, "one book, two turns, two orders", INK)
