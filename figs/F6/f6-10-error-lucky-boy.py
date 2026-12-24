"""F6, Chapter 10, fig:dye-error. The lucky boy, and the same colour with everybody who had a hand in it, along twenty months."""

from _f6_10 import FULL, GREY, INK, SLIP, SOFT, SOURCE, TODAY, VIOLET, WOOD, bold, box, figure, page, person, say, tint

HANDS = (("Hofmann", "an idea", GREY), ("William", "a second look", VIOLET), ("Church", "``go on''", SOURCE), ("Pullar", "``if''", SOURCE), ("Thomas", "ounces", WOOD), ("George", "savings", WOOD), ("Keith", "first vats", SOURCE))


@figure("f6-10-error-lucky-boy", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Left, in an orange frame: one bust with a violet drop and the words: a boy, a drop, rich. Right, in a blue frame: a line of time from Easter 1856 to December 1857 with seven busts over it: Hofmann, an idea; William, a second look; Church, go on; Pullar, if; "
            "Thomas, ounces; George, savings; Keith, first vats. An orange star stands at Easter 1856 with the word luck.")
def lucky(c):
    page(c, FULL, 2.6)
    box(c, 0.05, 0.1, 3.0, 6.0, SLIP, tint(SLIP, 0.95), 1.4)
    box(c, 3.3, 0.1, 13.4, 6.0, SOURCE, "white", 1.4)
    say(c, 1.52, 6.32, bold("the idea"), color=SLIP, size="small")
    say(c, 8.35, 6.32, bold("the people"), color=SOURCE, size="small")
    person(c, 1.52, 2.9, INK, 1.5)
    c.circle((1.52, 5.05), 0.2, n=30, color=VIOLET, fill=VIOLET, width=1.0)
    c.polygon([(1.35, 5.14), (1.69, 5.14), (1.52, 5.6)], color=VIOLET, fill=VIOLET, width=1.0)
    say(c, 1.52, 2.1, ["a boy, a drop,", "and he is rich"])
    c.path([(3.7, 2.0), (13.1, 2.0)], color=GREY, width=1.2, arrow="->")
    for k, (name, words, colour) in enumerate(HANDS):
        x = 4.05 + 1.4 * k
        y = 3.35 if k % 2 == 0 else 4.35
        c.segment((x, 2.0), (x, y - 0.75), color=SOFT, width=1.0)
        person(c, x, y, colour, 0.9)
        say(c, x, y - 0.24, bold(name))
        say(c, x, y - 0.62, words, color=GREY)
    c.circle((5.45, 2.0), 0.13, n=30, color=SLIP, fill=SLIP, width=0.8)
    say(c, 5.45, 1.62, ["Easter 1856:", "one piece of luck"], color=SLIP)
    c.circle((12.45, 2.0), 0.1, n=30, color=TODAY, fill="white", width=1.4)
    say(c, 12.1, 1.62, ["December 1857:", "in use"], color=TODAY)
    say(c, 8.75, 0.62, "twenty months of work and help", color=INK)
