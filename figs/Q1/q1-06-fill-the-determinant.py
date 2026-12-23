"""Q1, Chapter 6, fig:spi-fill-the-determinant, the still picture of interactive/fill-the-determinant: three electrons with spin up at three fixed places of a flat box."""

from _q1_06 import FULL, INK, KINETIC, SQUARE, WALL, electron, frame, np, page, psi, table, text

from chb.figlib import figure

H = 3.3
PLACES = (0.2, 0.45, 0.7)
value = lambda states: float(np.linalg.det(np.array([[psi(j, x) for j in states] for x in PLACES])))
GOOD, BAD = (1, 2, 3), (1, 2, 2)
assert abs(value(BAD)) < 1e-12 < 0.5 < abs(value(GOOD))


@figure("q1-06-fill-the-determinant", size=(FULL, H), kind="drawing",
        alt="Two boxes with the levels 1, 2 and 3 and three electrons at three fixed places. Left the states 1, 2, 3 are chosen, and the determinant is not zero. Right the states 1, 2, 2 are chosen. Two columns are equal and the determinant is zero.")
def fill(c):
    page(c, FULL, H)
    for i, st in enumerate((GOOD, BAD)):
        x = 0.5 + 6.9 * i
        text(c, x + 2.9, 7.75, "states " + ", ".join(map(str, st)), INK, size="normalsize")
        f = frame(c, (0, 1), (0, 11), (x + 0.4, 4.4, x + 5.4, 7.2))
        for w in (0, 1):
            c.segment(f(w, 0), f(w, 11), color=WALL, width=1.4)
        c.segment(f(0, 0), f(1, 0), color=INK, width=0.8)
        for j in (1, 2, 3):
            on = j in st
            c.segment(f(0, j * j), f(1, j * j), color=SQUARE if on else WALL, width=1.4 if on else 0.6, dash="solid" if on else "dotted")
            n = st.count(j)
            if n:
                text(c, *f(1, j * j), "$\\times$" + str(n) if n > 1 else "", KINETIC, "right", gap=3)
            text(c, *f(0, j * j), str(j), INK, "left", gap=4)
        for k, p in enumerate(PLACES):
            electron(c, *f(p, 0), 0.15, SQUARE)
            text(c, *(f(p, 0) - (0, 0.15)), str(k + 1), INK, "below", gap=2)
        m = [[f"{psi(j, p):.2f}".replace("-", "$-$") for j in st] for p in PLACES]
        eq = tuple(k for k in range(3) if st.count(st[k]) > 1)
        table(c, x + 2.05, 2.3, m, cols=eq, dx=1.05)
        v = value(st)
        text(c, x + 3.95, 2.3, "$\\rightarrow$", INK, size="normalsize")
        text(c, x + 5.05, 2.3, "$0$" if abs(v) < 1e-9 else f"${v:.2f}$", KINETIC if abs(v) < 1e-9 else SQUARE, size="large")
        text(c, x + 2.9, 0.55, "two equal columns" if eq else "three different columns", INK, size="small")
