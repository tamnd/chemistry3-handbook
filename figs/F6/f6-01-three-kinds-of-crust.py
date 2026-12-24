"""F6, Chapter 1, fig:fcm-crusts. Plant bodies, starch and a salt: what each says, and the doubt that goes with it."""

from _f6_01 import FULL, GREEN, GREY, SLIP, W, figure, grain, page, say, tint

ROWS = (("plant bodies", ["barley was in the pot"], ["a wild grass with", "the same bodies?"]),
        ("starch with holes", ["the grain had sprouted"], ["did it only get wet", "in the store?"]),
        ("calcium oxalate", ["beerstone: a drink", "from barley stood here"], ["from a vegetable?"]))


@figure("f6-01-three-kinds-of-crust", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Three rows. Glassy bodies with a wavy edge: barley was in the pot; doubt, a wild grass with the same bodies? Starch with holes: the grain had "
            "sprouted; doubt, did it only get wet in the store? Crystals of calcium oxalate: beerstone; doubt, from a vegetable?")
def crusts(c):
    page(c, FULL, 2.9)
    for x, t in ((1.6, "in the crust"), (4.0, ""), (7.0, "what it says"), (11.3, "the doubt")):
        say(c, x, 7.05, t, color=GREY)
    for k, (name, says, doubt) in enumerate(ROWS):
        y = 5.55 - 2.2 * k
        c.segment((0.1, y + 1.15), (W - 0.1, y + 1.15), color="light", width=0.8)
        if k == 0:
            for j, (dx, dy) in enumerate(((-0.75, 0.25), (0.15, -0.3))):
                up = [(1.6 + dx - 0.75 + 0.15 * i, y + dy + 0.2 + (0.12 if i % 2 else 0)) for i in range(11)]
                down = [(p, y + dy - 0.2 - (0.12 if i % 2 else 0)) for i, (p, _) in enumerate(up)]
                c.polygon(up + down[::-1], color=GREEN, fill=tint(GREEN, 0.8), width=1.0)
        elif k == 1:
            grain(c, 0.95, y, 0.5, 1, seed=5)
            grain(c, 2.15, y + 0.05, 0.55, 2, seed=8)
        else:
            for dx, dy, r in ((-0.8, 0.0, 0.42), (0.05, 0.25, 0.35), (0.75, -0.15, 0.5)):
                a = [(1.6 + dx, y + dy + r), (1.6 + dx + 0.7 * r, y + dy), (1.6 + dx, y + dy - r), (1.6 + dx - 0.7 * r, y + dy)]
                c.polygon(a, color="#475569", fill="#E2E8F0", width=1.0)
                c.segment(a[1], a[3], color="#475569", width=0.6)
                c.segment(a[0], a[2], color="#94A3B8", width=0.5)
        say(c, 3.15, y, name, pos="right")
        say(c, 6.1, y + 0.21 * (len(says) - 1), says, pos="right")
        say(c, 10.0, y + 0.21 * (len(doubt) - 1), doubt, pos="right", color=SLIP)
