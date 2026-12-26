"""P5, Chapter 2, fig:jmp-one-and-three. The density of an equal mixture of states 1 and 3 at five moments. Its mean stays."""

from _p5_02 import (
    BACK,
    FULL,
    GREY,
    MARK,
    SHAKE,
    Frame,
    figure,
    math,
    mixed,
    page,
    say,
    says,
    step,
    tint,
    walls,
)

H = 1.95


@figure("p5-02-mixture-of-one-and-three", size=(FULL, H), kind="graph",
        alt="Five graphs of the density in a box. It has two high hills near the walls, then three equal low hills, then one high hill in the middle, then three hills, then two again. The mark for the mean place is in the middle each time.")
def draw(c):
    page(c, FULL, H)
    assert abs(step(1, 3)) < 1e-9
    for k in range(5):
        x0, phase = 0.3 + 2.68 * k, math.pi * k / 2
        f = Frame(c, (0, 1), (0, 4.2), (x0, 1.35, x0 + 2.1, 3.85))
        walls(c, f)
        c.path([f(0, 0), *(f(i / 120, mixed(1, 3, i / 120, phase)) for i in range(121))], closed=True, color=GREY, width=1.3, fill=tint(GREY, 0.7), layer=BACK)
        x, y = f(0.5, 0)
        c.segment(f(0.5, 0), f(0.5, 4.1), color="light", width=0.8, dash="dashed")
        c.polygon([(x, y - 0.06), (x - 0.13, y - 0.32), (x + 0.13, y - 0.32)], color=SHAKE, width=0.6, fill=SHAKE, layer=MARK)
        say(c, x0 + 1.05, 0.75, ("start", "a quarter of a swing", "half a swing", "three quarters", "a full swing")[k], pos="center", size="footnotesize")
        say(c, x0 + 1.05, 4.3, ("at the walls", "", "in the middle", "", "at the walls")[k], pos="center", color="mutedtext", size="footnotesize")
    say(c, 0.3, 0.25, "mark: the mean place", color=SHAKE)
    says(c, 13.3, 0.25, "calculated")
