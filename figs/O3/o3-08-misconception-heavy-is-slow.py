"""O3, Chapter 8, fig:kie-wrong-heavy. The wrong picture of a race and the better one of one hill with two starts."""

from _o3_08 import FULL, GREY, HEAVY, LIGHT, ball, cross, figure, floor, frame, hook, page, road, say
@figure("o3-08-misconception-heavy-is-slow", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="On the left, with a cross, a race on a flat road: H is ahead of D. On the right, with a hook, one hill: H and D start from two floors, D "
            "from the lower one, and meet at the same height on the pass.")
def wrong_heavy(c):
    page(c, FULL, 2.45)
    for x, t in ((0.1, "not this: a race"), (6.85, "but this: two starts")):
        frame(c, x, 0.2, x + 6.5, 5.5)
        say(c, x + 3.25, 5.85, t)
    cross(c, 0.55, 5.05, 0.16)
    hook(c, 7.3, 5.05, 0.2)
    for y, x, t in ((3.4, 4.6, "H"), (1.7, 2.6, "D")):
        c.segment((0.6, y - 0.4), (6.1, y - 0.4), color="ink", width=1.2)
        ball(c, x, y, t)
        for k in range(3):
            c.segment((x - 0.55 - (0.35 if t == "H" else 0.2) * (k + 1), y - 0.14 + 0.14 * k), (x - 0.5, y - 0.14 + 0.14 * k), color=GREY, width=0.8)
    c.segment((5.8, 1.2), (5.8, 4.2), color=GREY, width=1.0, dash="dashed")
    road(c, [(8.4, 0.75), (11.2, 4.1), (13.0, 0.9)], width=1.4, x0=7.6)
    floor(c, 8.4, 2.05, 0.75, LIGHT)
    floor(c, 8.4, 1.2, 0.6, HEAVY)
    ball(c, 8.4, 2.32, "H")
    ball(c, 8.4, 1.57, "D", r=0.24)
    c.segment((7.6, 4.45), (11.8, 4.45), color="muted", width=0.7, dash="dotted")
    c.arrow((7.85, 2.05), (7.85, 4.45), color=LIGHT, width=1.1)
    c.arrow((9.1, 1.2), (9.1, 4.45), color=HEAVY, width=1.1)
    floor(c, 11.2, 4.45, 0.6, "ink")
    say(c, 11.2, 4.85, "one height for both")
