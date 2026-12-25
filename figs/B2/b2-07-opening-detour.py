"""B2, Chapter 7, fig:cit-opening. The straight way from an acetyl group to carbon dioxide is closed, and the way round is open."""

from _b2_07 import FULL, LABEL, RIGHT, WRONG, carbon, cross, figure, lines, page, polar, road, say

H = 2.75


@figure("b2-07-opening-detour", size=(FULL, H), kind="story",
        alt="Left, two marked carbon atoms, the acetyl group. A short straight arrow to the right is closed by a cross and a wall. It would lead to two molecules of carbon dioxide. Below it a long arrow goes round a circle with eight stations and comes to the same place. At the start of the circle four plain carbon atoms wait.")
def draw(c):
    page(c, FULL, H)
    y = 5.7
    for k in (0, 1):
        carbon(c, 1.5 + 0.5 * k, y, True)
    c.segment((1.7, y), (1.8, y), width=1.2)
    say(c, 1.75, y - 0.6, "acetyl group")
    c.path([(2.6, y), (6.0, y)], color=WRONG, width=1.3, dash="dashed")
    c.path([(7.4, y), (10.7, y)], color=WRONG, width=1.3, dash="dashed", arrow="->")
    for r in range(3):
        for k in range(2):
            x = 6.3 + 0.44 * k + (0.22 if r % 2 else 0) - 0.11
            c.rounded_rect(x, y - 0.5 + 0.34 * r, x + 0.4, y - 0.2 + 0.34 * r, 0.03, color="muted", fill="#E5E7EB", width=0.8)
    cross(c, 6.7, y + 0.85, 0.2)
    say(c, 8.9, y + 0.45, "one bond is in the way", color=WRONG)
    for k in (0, 1):
        say(c, 11.6 + 1.1 * k, y, r"$\mathrm{CO_2}$")
    # the way round: two atoms join four, eight stations
    X, Y, R = 6.7, 2.35, 1.55
    c.path([(1.75, y - 1.0), (1.75, 3.2), (3.0, 2.35), (4.75, 2.35)], color=RIGHT, width=1.8, arrow="->")
    for k in range(8):
        a = 180 - 45 * k
        road(c, X, Y, R, a - 9, a - 36, RIGHT, 1.8)
        p = polar(X, Y, R, a)
        c.circle(p, 0.2, fill="white", color=RIGHT, width=1.4)
        say(c, *p, f"{k + 1}", size="footnotesize")
    for k in range(4):
        carbon(c, X - 0.6 + 0.4 * k, Y + 0.3)
        if k:
            c.segment((X - 0.86 + 0.4 * k, Y + 0.3), (X - 0.74 + 0.4 * k, Y + 0.3), width=1.2)
    lines(c, X, Y - 0.3, ["four carbon", "atoms help"], size="footnotesize", line=0.36)
    for a, x in ((90, 11.6), (45, 12.7)):
        px, py = polar(X, Y, R + 0.27, a)
        c.path([(px, py), (px + 0.35, 4.55), (x, 4.55), (x, y - 0.4)] if a == 45 else [(px, py), (px, 4.95), (x, 4.95), (x, y - 0.4)],
               color=RIGHT, width=1.5, arrow="->")
    lines(c, 9.2, 2.55, ["the way of the cell:", "eight steps"], "right", RIGHT)
