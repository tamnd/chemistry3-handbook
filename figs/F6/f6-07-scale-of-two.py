"""F6, Chapter 7, fig:krl-scale-of-two. The same molecules on a scale with 1 and on a scale with 2 for hydrogen gas."""

from _f6_07 import GREY, INK, MOLECULE, SOURCE, figure, page, say


GASES = ("hydrogen", "ammonia", "water", "oxygen", "hydrogen chloride")


@figure("f6-07-scale-of-two", size=(4.77, 3.0), aspect="auto", kind="drawing",
        alt="Two upright rulers. On the left hydrogen gas is 1, ammonia 8.5, water 9, oxygen 16 and hydrogen chloride 18.25. On the "
            "right they are 2, 17, 18, 32 and 36.5, at the same heights. A red line at the height of one half of hydrogen gas reads 0.5 on "
            "the left and 1 on the right.")
def scale_of_two(c):
    page(c, 4.77, 3.0)
    Y = lambda m: 0.35 + 0.178 * m
    xl, xr = 2.6, 8.0
    for x, step, top in ((xl, 2, 20), (xr, 1, 40)):
        c.segment((x, Y(0)), (x, Y(39)), color=GREY, width=1.6)
        for m in range(4, 39, 2):
            side = -1 if x == xl else 1
            c.segment((x, Y(m)), (x + side * (0.22 if m % 10 == 0 else 0.12), Y(m)), color=GREY, width=0.9)
    say(c, xl, Y(39) + 0.3, "hydrogen gas = 1", color=GREY)
    say(c, xr, Y(39) + 0.3, "hydrogen gas = 2", color=SOURCE)
    for name in GASES:
        m = MOLECULE[name]
        up = {"ammonia": -0.12, "water": 0.14, "oxygen": -0.05, "hydrogen chloride": 0.05, "hydrogen": 0.1}[name]
        c.segment((xl, Y(m)), (xr, Y(m)), color=INK, width=0.9)
        say(c, xl - 0.4, Y(m) + up, f"{m / 2:g}", pos="left")
        say(c, xr + 0.4, Y(m) + up, f"{m:g}", pos="right", color=SOURCE)
        say(c, 5.3, Y(m) + (0.24 if name != "ammonia" else -0.24), name)
    c.segment((xl, Y(1)), (xr, Y(1)), color="#B4322A", width=2.4)
    say(c, xl - 0.4, Y(1) - 0.05, "0.5", pos="left", color="#B4322A")
    say(c, xr + 0.4, Y(1) - 0.05, "1", pos="right", color="#B4322A")
    say(c, xr + 1.0, Y(1) - 0.05, ["the piece in", "hydrogen chloride"], pos="right", color="#B4322A")
