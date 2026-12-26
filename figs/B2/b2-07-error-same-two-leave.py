"""B2, Chapter 7, fig:cit-error. Which two leave: the wrong picture and the right one."""

from _b2_07 import FULL, RIGHT, WRONG, carbon, cross, figure, hook, page, road, say

H = 2.5


@figure("b2-07-error-same-two-leave", size=(FULL, H), kind="drawing",
        alt="Two rings. Left, with a cross: two marked carbon atoms come in at the top, and the same two marked ones leave at the right as carbon dioxide. Right, with a tick: two marked ones come in, two plain ones leave, and the marked ones are still in the ring, among the four.")
def draw(c):
    page(c, FULL, H)
    c.segment((6.73, 0.2), (6.73, 6.1), color="#D5D9DE", width=0.8)
    for x0, good in ((0, False), (6.8, True)):
        X, Y, R = x0 + 2.9, 2.75, 1.3
        for k in range(4):
            road(c, X, Y, R, 130 - 90 * k, 52 - 90 * k, width=1.6)
        for k in (0, 1):
            carbon(c, X - 0.22 + 0.5 * k, 5.45, True)
        c.arrow((X, 5.05), (X, 4.25), width=1.4)
        say(c, X + 0.75, 5.45, "come in", "right")
        for k in range(4):
            carbon(c, X - 0.6 + 0.42 * k, Y, good and k > 1)
        c.arrow((X + R + 0.15, Y), (X + R + 0.9, Y), width=1.4)
        for k in (0, 1):
            carbon(c, X + R + 1.25 + 0.5 * k, Y, not good)
        say(c, X + R + 1.45, Y - 0.6, r"as $\mathrm{CO_2}$")
        (hook if good else cross)(c, x0 + 0.6, 5.45, 0.24, RIGHT if good else WRONG)
        say(c, X, 0.55, "Two others leave." if good else "The same two leave.")
