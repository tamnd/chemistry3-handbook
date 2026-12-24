"""F6, Chapter 13, fig:nmt-cold-drawing. The chains in a thread before and after the pull. The still picture of cold-drawing."""

from _f6_13 import FULL, GREY, INK, MARK, PIECE, SLIP, bold, box, chain, figure, math, page, rect, say, smooth, tint, wander


@figure("f6-13-cold-drawing", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="Left a short thick piece in which nine chains lie in all directions. An arrow, pulled, leads to a thin long piece of the same area. In it the chains lie side by side along the thread, and grey dashed lines join each "
            "chain to its neighbours at many places.")
def drawing(c):
    page(c, FULL, 2.7)
    rect(c, 0.2, 1.4, 4.0, 5.2, GREY, tint(PIECE, 0.93), 1.0)
    for k in range(9):
        chain(c, smooth(wander(200 + k, (0.35, 1.55, 3.85, 5.05), 26, 0.24)), MARK if k == 0 else PIECE, 2.2 if k == 0 else 1.5, 0)
    c.arrow((4.35, 3.3), (5.75, 3.3), color=SLIP, width=2.4)
    say(c, 5.05, 3.75, "pull", color=SLIP, size="small")
    y0, y1 = 2.45, 4.15
    rect(c, 6.1, y0, 13.3, y1, GREY, tint(PIECE, 0.93), 1.0)
    for k in range(6):
        y = y0 + 0.2 + 0.26 * k
        if k < 5:
            for i in range(16):
                u = 6.45 + 0.43 * i + 0.1 * (k % 2)
                c.segment((u, y + 0.04), (u, y + 0.22), color=GREY, width=1.0, dash="dotted")
        for a, b, col in ((6.2 + 0.35 * (k % 3), 9.3 + 0.5 * (k % 3), PIECE), (9.55 + 0.5 * (k % 3), 13.15 - 0.3 * (k % 2), MARK if k == 3 else PIECE)):
            chain(c, [(a + (b - a) * t / 40, y + 0.025 * math.sin(1.1 * t)) for t in range(41)], col, 2.2 if col == MARK else 1.5, 0)
    say(c, 2.1, 5.85, bold("before"), size="small")
    say(c, 9.7, 5.85, bold("after"), size="small")
    say(c, 2.1, 0.85, ["chains in all directions,", "few places to hold on"], color=INK)
    say(c, 9.7, 1.65, ["chains side by side, and many weak forces from neighbour", "to neighbour (dotted): strong along the thread"], color=INK)
