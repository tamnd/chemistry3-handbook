"""P4, Chapter 8, fig:pas-check-find-the-pass. Lines of equal energy on an invented surface, with four letters."""

from _p4_08 import FULL, INK, SMALL, frame, math, np, page, pl

from chb.figlib import figure

W, H = 0.8 * FULL, 3.0


def low(x, y):
    """An invented energy in kJ/mol: a high plain with two wells and a pass between them."""
    return 120 - 116 * math.exp(-((x + 1.75) / 1.5) ** 2 - ((y + 0.7) / 1.35) ** 2) - 100 * math.exp(-((x - 1.75) / 1.5) ** 2 - ((y - 0.5) / 1.35) ** 2)


Y = np.linspace(-1.5, 1.5, 601)
P = (0.02, -0.12)
A, B, D = (-0.5, 1.75), (-1.75, -0.7), (3.3, -2.0)
assert low(*B) < 6 and low(*D) > 105 and 50 < low(*P) < 80 and low(*P) < low(*A) < low(*D)


@figure("p4-08-check-find-the-pass", size=(W, H), kind="graph",
        alt="Lines of equal energy with the numbers 20 to 110. There are two wells, one at the left and one at the right. The letter A stands at the top, B in the left well, C between "
            "the wells, and D at the lower right.")
def find(c):
    page(c, W, H)
    f = frame(c, (-3.9, 3.9), (-2.6, 2.6), (0.15, 0.15, 10.6, 7.45))
    (x0, x1), (y0, y1) = f.xr, f.yr
    c.path([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], closed=True, color="muted", width=0.8)
    for v in (20, 40, 60, 70, 80, 90, 100, 110):
        for q in pl.contour(low, (x0, x1, y0, y1), v, n=120):
            c.path([f(*r) for r in q], color=INK if v < 70 else "muted", width=0.9)
    for v, near in ((20, (-1.75, 0.0)), (40, (-1.75, 0.4)), (60, (-1.75, 0.8)), (20, (1.75, 1.0)), (40, (1.75, 1.2)), (60, (1.75, 1.6)), (90, (1.75, 2.0)), (90, (-1.75, 1.35)),
                    (110, (1.6, -2.2))):
        q = min((tuple(r) for u in pl.contour(low, (x0, x1, y0, y1), v, n=120) for r in u), key=lambda r: math.dist(r, near))
        c.text(f(*q), str(v), pos="center", size=SMALL, color="muted", halo=True)
    for name, p in zip("ABCD", (A, B, P, D), strict=True):
        c.circle(f(*p), 0.27, n=40, color=INK, fill="white", width=1.2)
        c.text(f(*p), name, pos="center")
