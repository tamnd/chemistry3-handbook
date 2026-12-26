"""M1, Chapter 12, fig:rop-compost. Seven surroundings, their temperature, and whether polylactide broke down in the tests."""

from _m1_12 import FULL, GREY, RIGHT, W, WRONG, cross, figure, hook, page, tint, words

PLACES = (("fresh water", 21, 21, 0), ("soil", 25, 28, 0), ("home compost", 28, 28, 0), ("sea water", 30, 30, 0), ("water without air", 35, 35, 0),
          ("digester without air", 52, 52, 1), ("industrial compost", 58, 58, 1))


@figure("m1-12-compost-needs-heat", size=(FULL, 2.45), kind="graph",
        alt="Seven surroundings on a scale from 0 to 70 degrees Celsius: fresh water 21, soil 25 to 28, home compost 28, sea water 30, water without air 35, digester without air 52, industrial compost 58. Only the last two have a hook, the others have a cross.")
def f(c):
    page(c, FULL, 2.45)
    x0, x1, y0 = 3.9, W - 1.2, 1.1

    def x(t):
        return x0 + (x1 - x0) * t / 70
    for t in range(0, 71, 10):
        c.segment((x(t), y0), (x(t), 5.75), color="#D4D4D8", width=0.7)
        words(c, x(t), y0 - 0.28, str(t), GREY)
    words(c, (x0 + x1) / 2, 0.3, "temperature of the test, °C")
    for k, (name, a, b, ok) in enumerate(PLACES):
        y = 1.45 + 0.65 * k
        colour = RIGHT if ok else WRONG
        words(c, x0 - 0.25, y, name, pos="left")
        c.segment((x0, y), (x(a), y), color=tint(colour, 0.5), width=1.4)
        if a != b:
            c.segment((x(a), y), (x(b), y), color=colour, width=4)
        else:
            c.circle((x(a), y), 0.12, fill=colour, color=colour)
        words(c, x(b) + 0.25, y, f"{a} to {b}" if a != b else str(a), pos="right")
        (hook if ok else cross)(c, W - 0.55, y, colour=colour)
