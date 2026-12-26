"""M1, Chapter 3, fig:avg-seesaw. A ruler that balances at the number average or at the mass average."""

from _m1_03 import FULL, GREY, INK, MASS, NUM, bold, figure, page, rect, say, tint

HEAVY = [(10, 10), (10, 10), (40, 40)]                    # place on the ruler, weight
assert sum(x for x, _ in HEAVY) / 3 == 20 and sum(x * w for x, w in HEAVY) / 60 == 30


@figure("m1-03-seesaw-of-two-averages", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two rulers from 0 to 50 kilograms per mole, each on a wedge. On the upper one stand three equal weights, two at 10 and one at 40, and the wedge is at 20. On the lower one the weight at 40 is four times as heavy as each of those at 10, "
            "and the wedge is at 30.")
def seesaw(c):
    page(c, FULL, 2.75)
    for y, ink, at, words, equal in ((4.45, NUM, 20, ["each chain", "weighs the same"], True), (1.1, MASS, 30, ["each chain weighs", "as much as it is"], False)):
        def x(v):
            return 4.1 + 0.172 * v
        rect(c, x(-1), y - 0.13, x(51), y, GREY, "#EFE3C2", 0.9)
        for v in range(0, 51, 10):
            c.segment((x(v), y - 0.13), (x(v), y), color=GREY, width=0.8)
            if v != at:
                say(c, x(v), y - 0.38, str(v), color=GREY)
        c.polygon([(x(at), y - 0.13), (x(at) - 0.36, y - 0.72), (x(at) + 0.36, y - 0.72)], color=ink, fill=tint(ink, 0.45), width=1.2)
        say(c, x(at) - 0.5, y - 0.72, bold(f"{at} kg/mol"), pos="left", color=ink)
        side = 0.52 if equal else 0.4
        for k in (0, 1):
            rect(c, x(10) - side / 2, y + k * side, x(10) + side / 2, y + (k + 1) * side, ink, tint(ink, 0.7), 0.9)
        big = side if equal else 2 * side
        rect(c, x(40) - big / 2, y, x(40) + big / 2, y + big, ink, tint(ink, 0.7), 0.9)
        say(c, 0.15, y + 0.75, [bold(w) for w in words], pos="right", color=ink)
    say(c, x(50), 0.3, "molar mass in kg/mol", pos="left", color=GREY)
    c.segment((0.1, 3.05), (13.3, 3.05), color="#E5E7EB", width=0.8)
    assert INK
