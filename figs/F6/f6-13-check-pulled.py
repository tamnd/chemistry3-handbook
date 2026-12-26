"""F6, Chapter 13, fig:nmt-check-pulled. Check question: the inside of three threads."""

from _f6_13 import FULL, GREY, PIECE, bold, chain, figure, math, page, places, rect, say, smooth, tint, wander


@figure("f6-13-check-pulled", size=(FULL, 2.0), aspect="auto", kind="story",
        alt="The inside of three threads that run from left to right. In thread A long chains lie in loops, in all directions. In thread B the chains lie side by side along the thread. Thread C is full of small round molecules.")
def pulled(c):
    page(c, FULL, 2.0)
    for k, name in enumerate("ABC"):
        y = 3.55 - 1.65 * k
        rect(c, 1.0, y, 13.3, y + 1.35, GREY, tint(PIECE, 0.93), 1.0)
        say(c, 0.4, y + 0.67, bold(name), size="large")
        if name == "A":
            for i in range(9):
                x = 1.15 + 1.27 * i
                chain(c, smooth(wander(300 + i, (x, y + 0.12, min(13.15, x + 2.0), y + 1.23), 24, 0.17)), PIECE, 1.4, 0)
        elif name == "B":
            for i in range(6):
                for a, b in ((1.15 + 0.4 * (i % 3), 6.6 + 0.6 * (i % 3)), (6.9 + 0.6 * (i % 3), 13.15 - 0.4 * (i % 2))):
                    chain(c, [(a + (b - a) * t / 50, y + 0.18 + 0.2 * i + 0.025 * math.sin(1.1 * t)) for t in range(51)], PIECE, 1.4, 0)
        else:
            for u, v in places(9, (1.2, y + 0.18, 13.1, y + 1.17), 95, 0.27):
                c.circle((u, v), 0.1, n=18, color=PIECE, fill=tint(PIECE, 0.45), width=0.8)
