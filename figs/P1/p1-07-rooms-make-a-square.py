"""P1, Chapter 7, fig:per-rooms-make-a-square. The rooms of s, p, d and f laid as corners around each other: 1 + 3 + 5 + 7 = 4 x 4."""

from _p1_07 import BLOCK, tint

from chb.figlib import WIDE, figure


@figure("p1-07-rooms-make-a-square", size=(WIDE, 1.95), kind="drawing",
        alt="Four squares that grow. One room of s is a square of 1. With the 3 rooms of p laid around it as a corner it is a square of 2 by 2. With the 5 rooms "
            "of d it is 3 by 3, and with the 7 rooms of f 4 by 4. Under them stand the row lengths 2, 8, 18 and 32.")
def rooms_make_a_square(c):
    u, x0, total = 0.62, 0.0, []
    for size in range(1, 5):
        rooms = {b: 0 for b in "spdf"}
        for i in range(size):
            for j in range(size):
                b = "spdf"[max(i, j)]
                rooms[b] += 1
                x, y = x0 + u * i, u * j
                c.polygon([(x, y), (x + u, y), (x + u, y + u), (x, y + u)], fill=tint(BLOCK[b], 0.55), color="ink", width=0.6)
                c.text((x + u / 2, y + u / 2), b, pos="center", size="small")
        assert [n for n in rooms.values() if n] == [2 * q + 1 for q in range(size)]
        total.append(2 * sum(rooms.values()))
        mid = x0 + u * size / 2
        c.label((mid, -0.42), rf"2 \times {size}^2 = {2 * size * size}", pos="center")
        x0 += u * size + 1.45
    assert total == [2, 8, 18, 32]
    c.view(-0.8, x0 - 0.9, -0.8, 2.65)
