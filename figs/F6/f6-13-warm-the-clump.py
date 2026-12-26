"""F6, Chapter 13, fig:nmt-warm. The clump and the chain cold, warm and warmer. The still picture of warm-the-clump."""

from _f6_13 import FULL, GREY, SLIP, bold, box, chain, figure, math, page, ring, say, smooth, tint, wander

# the middle of each of the twelve rings: one crowd, four crowds of three, all by themselves
COLD = [(0.62 * (k % 4) + 0.31 * (k // 4 % 2), 0.58 * (k // 4)) for k in range(12)]
WARM = [(gx + dx, gy + dy) for gx, gy in ((-0.3, 0.0), (1.55, -0.05), (-0.2, 1.3), (1.6, 1.35)) for dx, dy in ((0, 0), (0.62, 0), (0.31, 0.56))]
LOOSE = [(-0.45 + 0.85 * (k % 4) + 0.25 * (k // 4 % 2), -0.05 + 0.85 * (k // 4) + 0.12 * (-1) ** k) for k in range(12)]
STATE = (("cold", COLD, 1), ("warmer", WARM, 4), ("warmer still", LOOSE, 12))


@figure("f6-13-warm-the-clump", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="Two rows of three fields, from cold to warm. Above, twelve small rings: first one crowd, then four crowds of three, then twelve single rings. The counts are 1, 4 and 12. Below, one chain with thirty-six beads. It changes its form and "
            "stays one piece. The counts are 1, 1 and 1.")
def warm(c):
    page(c, FULL, 3.1)
    for k, (word, spots, n) in enumerate(STATE):
        x = 1.75 + 3.95 * k
        say(c, x + 1.85, 7.55, bold(word), size="small", color=SLIP if k else GREY)
        fill = tint(SLIP, (0.98, 0.93, 0.85)[k])
        for y in (0.15, 3.75):
            box(c, x, y, x + 3.75, y + 3.45, GREY, fill, 0.8)
        for i, a in enumerate(spots):
            p = (x + 0.95 + a[0], 4.8 + a[1])
            for b in spots[:i]:
                d = math.dist(a, b)
                if d < 0.75:
                    u = 0.28 / d
                    q = (x + 0.95 + b[0], 4.8 + b[1])
                    c.segment((p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])), (q[0] - u * (q[0] - p[0]), q[1] - u * (q[1] - p[1])), color=GREY, width=1.1, dash="dashed")
            ring(c, *p, 0.2, turn=0.9 * i, bead=0.07)
        way = wander((3, 21, 8)[k], (x + 0.4, 0.95, x + 3.35, 3.25), 36, 0.33)
        chain(c, smooth(way, 2), bead=0.075, every=2)
        say(c, x + 1.87, 4.02, f"pieces to count: {n}")
        say(c, x + 1.87, 0.42, "pieces to count: 1")
    say(c, 0.05, 5.6, [bold("clump")], pos="right", size="small")
    say(c, 0.05, 2.0, [bold("chain")], pos="right", size="small")
