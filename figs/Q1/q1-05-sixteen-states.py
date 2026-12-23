"""Q1, Chapter 5, fig:hat-sixteen-states. One box for each state: the odd numbers 1, 3, 5, 7 as corners around a growing square."""

from _q1_05 import INK, KINETIC, MOST, POTENTIAL, SQUARE, TOTAL, page, text, tint

from chb.figlib import figure

H = 2.02
SIDE = 0.68
COLOUR = (TOTAL, KINETIC, POTENTIAL, SQUARE)


@figure("q1-05-sixteen-states", size=(MOST, H), kind="drawing",
        alt="Four squares of 1, 4, 9 and 16 boxes. In each square the box at the lower left is marked s, the three boxes around it p, the next five d, and the next seven f. Under the squares stand the numbers of states 1, 4, 9 and 16, and with "
            "two spins 2, 8, 18 and 32.")
def squares(c):
    page(c, MOST, H)
    x, y = 2.15, 1.75
    text(c, 1.75, 1.05, "states", INK, "left", gap=0)
    text(c, 1.75, 0.45, "two spins", INK, "left", gap=0)
    for n in (1, 2, 3, 4):
        count = 0
        for i in range(n):
            for j in range(n):
                l = max(i, j)
                count += 1
                a, b = x + i * SIDE, y + j * SIDE
                c.path([(a, b), (a + SIDE - 0.06, b), (a + SIDE - 0.06, b + SIDE - 0.06), (a, b + SIDE - 0.06)], closed=True, color=COLOUR[l], fill=tint(COLOUR[l], 0.84), width=0.8)
                text(c, a + SIDE / 2 - 0.03, b + SIDE / 2 - 0.03, "spdf"[l], COLOUR[l], gap=0, size="small")
        assert count == n * n == sum(2 * l + 1 for l in range(n))
        w = n * SIDE - 0.06
        text(c, x + w / 2, y + w + 0.38, f"$n = {n}$", INK)
        text(c, x + w / 2, 1.05, str(n * n), INK, size="small")
        text(c, x + w / 2, 0.45, str(2 * n * n), INK, size="small")
        x += max(w, 0.9) + 0.85
