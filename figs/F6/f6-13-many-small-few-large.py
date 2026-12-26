"""F6, Chapter 13, fig:nmt-many-few. Equal grams on two sides of a page: many small particles push high, few long ones push little."""

from _f6_13 import FULL, GREY, SOURCE, bold, chain, figure, page, pipe, places, ring, say, smooth, wander


@figure("f6-13-many-small-few-large", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="Two vessels, each with a wall with holes in the middle and a pipe on the right half. In the left vessel many small rings swim at the right of the wall, and the liquid stands high in the pipe. In the right vessel three long chains "
            "swim there, and the liquid stands only a little above the level outside.")
def two(c):
    page(c, FULL, 3.1)
    for x, high, name in ((0.9, 3.5, "many small ones"), (7.75, 0.45, "few long ones")):
        solvent, room, px, top = pipe(c, x, 1.15, high, 4.8, 2.3, 3.9)
        if high > 1:
            for k, (u, v) in enumerate(places(4, (room[0] + 0.05, room[1], room[2], room[3]), 20, 0.31)):
                ring(c, u, v, 0.11, turn=k, bead=0.045)
        else:
            for k in range(3):
                chain(c, smooth(wander(40 + k, room, 20, 0.2), 2), bead=0.045, every=2)
        c.arrow((px + 0.55, top), (px + 0.55, top + high), color=SOURCE, width=1.5)
        c.segment((px + 0.2, top + high), (px + 0.72, top + high), color=SOURCE, width=0.8)
        say(c, px + 0.75, top + high / 2 if high > 1 else top + 0.75, "the push", pos="right", color=SOURCE)
        c.arrow((x + 1.9, 2.3), (x + 2.95, 2.3), color=GREY, width=1.6)
        say(c, x + 1.05, 1.75, "solvent", color=GREY)
        say(c, x + 2.4, 0.72, bold(name), size="small")
    say(c, 6.73, 0.25, "The same grams in the same litre. The solvent goes through the wall.", color=GREY)
