"""P2, Chapter 7, fig:cat-each-path. Two paths between the same two sides. At equilibrium each of them is balanced by itself."""

from _p2_07 import MARK, PEROXIDE, RED

from chb.figlib import FULL, figure, tint

GOOD = ((1, 1), (3, 3))                                # molecules each way in the same time, old path and new path
BAD = ((1, 1), (3, 1))
assert all(a == b for a, b in GOOD) and BAD[1][0] != BAD[1][1]


@figure("p2-07-each-path", size=(FULL, 1.95), kind="drawing",
        alt="Two pictures, each with a box for the start and a box for the products. (a) On the old path one molecule goes each way, on the new path "
            "three go each way. The boxes keep their levels. (b) On the new path three go there and one comes back. The box of the products fills up, and "
            "this cannot happen.")
def each_path(c):
    for x0, paths, words, ok in ((0, GOOD, "(a) each path is balanced", True), (9.2, BAD, "(b) this catalyst cannot exist", False)):
        for x, name in ((x0, "start"), (x0 + 5.9, "products")):
            c.rounded_rect(x, 0, x + 1.7, 3.4, 0.15, width=1.0, fill=tint(PEROXIDE, 0.85))
            c.text((x + 0.85, 3.4), name, pos="above", gap=4)
        for (there, back), y, path, colour in ((paths[0], 2.75, "old path", PEROXIDE), (paths[1], 1.15, "new path", MARK if ok else RED)):
            n = there + back
            for i in range(n):
                h = y + 0.2 * ((n - 1) / 2 - i)
                a, b = (x0 + 1.95, h), (x0 + 5.65, h)
                c.arrow(*((a, b) if i < there else (b, a)), color=colour, width=1.1)
            c.text((x0 + 3.8, y + 0.1 * n + 0.08), path, pos="above", color=colour, gap=2)
        c.text((x0 + 3.8, -0.5), words, pos="center", **({} if ok else {"color": RED}))
