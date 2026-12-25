"""P5, Chapter 2, fig:jmp-swinging. Nitrogen and carbon monoxide shake: the centre of the charge stands still, or it moves."""

from _p5_02 import FULL, GREY, MARK, SHAKE, atom, figure, math, page, say, says

H = 2.5
BOND = 1.75


def row(c, x0, a, b, way, moments=5):
    for k in range(moments):
        s = math.sin(math.pi * k / 2)
        y = 4.55 - 0.78 * k
        d = BOND + 0.42 * s
        c.segment((x0 - d / 2, y), (x0 + d / 2, y), color=GREY, width=2.0)
        atom(c, x0 - d / 2, y, a, 0.27)
        atom(c, x0 + d / 2, y, b, 0.27)
        c.circle((x0 + way * s, y), 0.09, color="ink", width=0.5, fill="white", layer=MARK)
        c.circle((x0 + way * s, y), 0.045, color="ink", width=0.5, fill="ink", layer=MARK)


@figure("p5-02-swinging-charge", size=(FULL, H), kind="drawing",
        alt="Two molecules at five moments of one shake, one below the other. In nitrogen the mark for the centre of the charge stays on a straight line. In carbon monoxide the mark swings to one side and to the other side.")
def draw(c):
    page(c, FULL, H)
    for x, name, a, b, way, verdict, colour in ((3.3, "nitrogen", "N", "N", 0.0, "it stands still", GREY), (8.3, "carbon monoxide", "C", "O", 0.28, "it swings", SHAKE)):
        say(c, x, 5.75, name, pos="center", size="normalsize")
        c.segment((x, 5.1), (x, 1.05), color=GREY, width=0.7, dash="dashed")
        row(c, x, a, b, way)
        if way:
            c.path([(x + way * math.sin(math.pi / 2 * t / 20), 4.55 - 0.78 * t / 20) for t in range(81)], color=SHAKE, width=1.1)
        say(c, x, 0.75, verdict, pos="center", color=colour)
    say(c, 0.1, 0.75, "mark:", color="mutedtext")
    for k, w in enumerate(("rest", "long", "rest", "short", "rest")):
        say(c, 0.1, 4.55 - 0.78 * k, w, color="mutedtext")
    c.arrow((10.6, 4.8), (10.6, 1.3), color=GREY, width=0.8)
    say(c, 10.8, 1.4, "time", color="mutedtext")
    c.circle((10.9, 3.6), 0.09, color="ink", width=0.5, fill="white", layer=MARK)
    c.circle((10.9, 3.6), 0.045, color="ink", width=0.5, fill="ink", layer=MARK)
    say(c, 11.15, 3.6, "centre of", color="ink")
    say(c, 11.15, 3.2, "the charge")
    says(c, 13.3, 0.25, "drawn, shake 15 times too large, the way of the charge still larger")
