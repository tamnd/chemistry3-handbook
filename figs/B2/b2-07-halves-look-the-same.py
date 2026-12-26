"""B2, Chapter 7, fig:cit-halves. Succinate can be turned round in its pocket. Citrate cannot."""

from _b2_07 import FULL, GREY, RIGHT, SMALL, cross, figure, hook, page, road, say, tint

H = 3.0
ARM, ACID, OH = "#374151", "#1D4ED8", "#BE123C"


def pocket(c, x, y, spots):
    c.path([(x - 1.35, y + 0.35), (x - 1.35, y - 0.55), (x + 1.35, y - 0.55), (x + 1.35, y + 0.35)], color=GREY, width=2.4)
    for dx, dy, t in spots:
        say(c, x + dx, y + dy, t, color="mutedtext", size=SMALL)


def end(c, x, y, words, ink):
    c.circle((x, y), 0.38 if words == "acid" else 0.3, fill=tint(ink, 0.8), color=ink, width=1.1)
    say(c, x, y, words, color=ink, size=SMALL)


@figure("b2-07-halves-look-the-same", size=(FULL, H), kind="mechanism",
        alt="Left, succinate as a chain with two like ends a and b in a pocket. After half a turn the ends b and a lie in the same places, and the picture is the same: a tick. Right, citrate, a middle atom with two arms a and b, an OH above and a third carboxylate below. In the pocket the OH lies at its own spot. After half a turn the arms have changed places, but the OH points down, away from its spot: a cross.")
def draw(c):
    page(c, FULL, H)
    c.segment((6.73, 0.2), (6.73, 7.4), color="#D5D9DE", width=0.8)
    say(c, 3.3, 7.25, "succinate")
    say(c, 10.1, 7.25, "citrate")
    for k in (0, 1):
        x, y = 1.75 + 3.2 * k, 3.6
        a, b = ("a", "b") if not k else ("b", "a")
        c.path([(x - 0.95, y), (x - 0.3, y), (x + 0.3, y), (x + 0.95, y)], color=ARM, width=2)
        end(c, x - 0.95, y, a, ACID)
        end(c, x + 0.95, y, b, ACID)
        pocket(c, x, y, ())
        # citrate
        x = 8.4 + 3.4 * k
        c.path([(x - 0.95, y), (x + 0.95, y)], color=ARM, width=2)
        c.segment((x, y - 0.85), (x, y + 0.85), color=ARM, width=2)
        end(c, x - 0.95, y, a, ACID)
        end(c, x + 0.95, y, b, ACID)
        up = y + 0.95 if not k else y - 0.95
        down = y - 0.95 if not k else y + 0.95
        end(c, x, up, "OH", OH)
        end(c, x, down, "acid", ACID)
        c.path([(x - 1.35, y + 0.35), (x - 1.35, y - 1.4), (x + 1.35, y - 1.4), (x + 1.35, y + 0.35)], color=GREY, width=2.4)
        c.path([(x - 0.42, y + 1.5), (x + 0.42, y + 1.5)], color=OH, width=2.4)
        say(c, x, y + 1.8, "spot for OH", color=OH, size=SMALL)
    for x in (3.35, 10.1):
        road(c, x, 5.0 if x < 6 else 5.55, 0.5, 200, -20, RIGHT, 1.6)
        say(c, x, 5.75 if x < 6 else 6.3, "turned round", size=SMALL)
    hook(c, 3.35, 1.55, 0.26)
    say(c, 3.35, 0.8, "The same thing lies in the pocket.")
    cross(c, 10.1, 1.55, 0.2)
    say(c, 10.1, 0.8, "The OH is at the wrong side.")
