"""F6, Chapter 7, fig:krl-half-of-hydrogen. The shares of hydrogen as bricks of 1. The still picture of the moving figure krl-cannizzaro-machine."""

from _f6_07 import FULL, GREY, INK, SOURCE, figure, math, page, say, share, wall


GASES = ("hydrogen", "hydrogen chloride", "water", "ammonia", "ethene", "propene", "ethanol", "diethyl ether")
VALUES = [int(share("hydrogen", g)) for g in GASES]
assert VALUES == [2, 1, 2, 3, 4, 6, 6, 10] and math.gcd(*VALUES) == 1


@figure("f6-07-half-of-hydrogen", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Eight bars built from bricks of 1: the free gas has 2, hydrogen chloride 1, water 2, ammonia 3, ethene 4, propene 6, "
            "ethanol 6 and ether 10. The free gas is marked: two bricks. Hydrogen chloride is marked: one brick.")
def half_of_hydrogen(c):
    page(c, FULL, 2.6)
    for k, (name, v) in enumerate(zip(GASES, VALUES, strict=True)):
        y = 5.75 - 0.72 * k
        say(c, 3.6, y, "hydrogen, the free gas" if k == 0 else name, pos="left", color=SOURCE if k == 0 else INK)
        end = wall(c, 3.85, y, 0.72, v, 1, "H", h=0.5)
        say(c, end + 0.2, y, str(v), pos="right", color=SOURCE)
    say(c, 6.0, 5.75, "a molecule has two bricks", pos="right", color=INK)
    say(c, 6.0, 5.03, "one brick: the molecule of the free gas was cut", pos="right", color=INK)
    c.segment((3.85, 6.25), (3.85, 0.4), color=GREY, width=1.0)
    say(c, 3.85, 6.42, "hydrogen in one molecule, one brick = 1", pos="right", color=GREY)
