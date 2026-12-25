"""B2, Chapter 7, fig:cit-schemes. A line, a line with a branch, and a circle for the same substances."""

from _b2_07 import FULL, SMALL, figure, page, road, say

H = 3.3


@figure("b2-07-three-schemes", size=(FULL, H), kind="story",
        alt="Three schemes. Line: sugar, citrate, the acids with four carbon atoms, carbon dioxide and water, one below the other. Line with a branch: sugar burns on a road of its own; beside it the four-carbon acids hand electrons on, with an arrow to and fro, and a side street from citrate leads to them. Circle: something from sugar and oxaloacetate make citrate, citrate leads to the four-carbon acids, and these lead back.")
def draw(c):
    page(c, FULL, H)
    for k, t in enumerate(("line", "line with a branch", "circle")):
        c.rounded_rect(0.1 + 4.45 * k, 0.1, 4.4 + 4.45 * k, 7.6, 0.12, color="#D5D9DE", width=0.8)
        say(c, 2.25 + 4.45 * k, 8.0, t, color="mutedtext")

    def down(x, y0, y1):
        c.arrow((x, y0), (x, y1), width=1.3)

    burnt = r"$\mathrm{CO_2}$, water"
    for t, y in (("sugar", 6.9), ("citrate", 4.95), ("four-carbon acids", 3.0), (burnt, 1.05)):
        say(c, 2.25, y, t)
    for y in (6.6, 4.65, 2.7):
        down(2.25, y, y - 1.3)
    x = 5.6
    say(c, x, 6.9, "sugar")
    down(x, 6.6, 1.4)
    say(c, x + 0.2, 1.05, burnt)
    say(c, 7.95, 6.0, "citrate")
    down(7.95, 5.7, 4.35)
    say(c, 7.95, 3.98, "four-carbon")
    say(c, 7.95, 3.56, "acids")
    c.path([(6.95, 3.85), (5.75, 3.85)], width=1.3, arrow="<->")
    say(c, 6.35, 3.4, r"$\mathrm{e^-}$")
    X, Y, R = 11.15, 3.1, 1.55
    say(c, X, 6.9, "sugar")
    down(X, 6.6, 4.85)
    say(c, X + 0.15, 5.75, "a part of it", "right", size=SMALL)
    for a, b in ((82, 14), (-14, -152), (164, 98)):
        road(c, X, Y, R, a, b, width=1.6)
    say(c, X + 1.35, Y + 0.02, "citrate")
    say(c, X - 1.2, Y + 0.05, "oxalo-")
    say(c, X - 1.2, Y - 0.35, "acetate")
    say(c, X, Y - 2.0, "four-carbon acids")
