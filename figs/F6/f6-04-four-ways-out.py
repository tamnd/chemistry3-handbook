"""F6, Chapter 4, fig:phg-four-ways. The four ways to save phlogiston from the seven ounces, each with the test that could end it."""

from _f6_04 import FULL, GREY, INK, LEAF, POWDER, RED, SOURCE, WOOD, box, card, figure, flame, glass, ingot, marks, page, say, tint


@figure("f6-04-four-ways-out", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four cards side by side, numbered 1 to 4. 1: fire has weight and goes in; test: weigh the closed glass. 2: the calx is "
            "denser; test: think about wool in a bag. 3: phlogiston lifts like a cork; test: weigh the air. 4: one goes out, one "
            "comes in; test: catch both. The first three have a closed bar at the foot, the fourth has an open one.")
def four_ways_out(c):
    page(c, FULL, 2.75)
    ways = (("1", ["Fire has weight,", "and it goes in."], ["Weigh the", "closed glass."], "closed, 1774", RED), ("2", ["The calx", "is denser."], ["Press wool into", "a bag. Weigh it."], "closed by thinking", RED),
            ("3", ["Phlogiston lifts", "like a cork."], ["Weigh a litre", "of air."], "closed by a sum", RED), ("4", ["One goes out,", "one comes in."], ["Catch what goes", "and what comes."], "open in 1774", LEAF))
    for k, (n, way, test, end, colour) in enumerate(ways):
        x = 1.73 + 3.34 * k
        card(c, x - 1.6, 0.12, x + 1.6, 6.85, GREY, k=0.96)
        say(c, x, 6.35, rf"\textbf{{{n}}}", size="Large", color=SOURCE)
        say(c, x, 5.55, way, lead=0.46)
        if n == "1":
            glass(c, x, 3.65, 0.5, skin=True)
            for s in (-0.3, 0.05, 0.4):
                flame(c, x + s - 0.05, 2.65, 0.42)
        elif n == "2":
            ingot(c, x - 0.6, 3.1, 1.1, 0.6)
            for p in ((0.4, 3.12), (0.4, 3.5), (0.78, 3.12), (0.78, 3.5)):
                box(c, x + p[0], p[1], x + p[0] + 0.36, p[1] + 0.36, POWDER, INK, 0.7)
        elif n == "3":
            c.segment((x, 3.0), (x, 4.0), color=GREY, width=0.8)
            box(c, x - 0.5, 4.0, x + 0.5, 4.4, tint(WOOD, 0.5), WOOD, 1.0)
            ingot(c, x, 2.7, 1.0, 0.32)
            c.arrow((x + 0.8, 3.3), (x + 0.8, 4.3), color=SOURCE, width=1.6)
        else:
            ingot(c, x, 3.2, 1.2, 0.45)
            c.arrow((x - 0.35, 3.9), (x - 0.85, 4.5), color=GREY, width=1.5)
            marks(c, [(x - 0.95, 4.65)])
            c.arrow((x + 0.9, 4.5), (x + 0.45, 3.9), color=SOURCE, width=1.9)
        c.segment((x - 1.4, 2.4), (x + 1.4, 2.4), color=GREY, width=0.6)
        say(c, x, 1.98, test, lead=0.46)
        box(c, x - 1.5, 0.25, x + 1.5, 0.95, tint(colour, 0.85), colour, 0.9)
        say(c, x, 0.6, end, color=colour)
