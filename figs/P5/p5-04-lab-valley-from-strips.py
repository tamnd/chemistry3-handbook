"""P5, Chapter 4, fig:shk-lab-valley. The height of each rung of the paper ladder, the mark from the heats, four measured rungs."""

from _p5_04 import (
    FULL,
    MARK,
    RIGHT,
    SHAKE,
    Frame,
    across,
    figure,
    page,
    places,
    say,
    says,
    upright,
)

H = 3.1
FIRST, LESS = 115.4, 4.2                      # mm, from the text of the lab


@figure("p5-04-lab-valley-from-strips", size=(FULL, H), kind="graph",
        alt="The height of each rung of the paper ladder in millimetres against its number from 0 to 28. The open rings rise steeply at first and then bend over to 1644. The first four rungs are filled dots, they are measured. A dashed line marks 1430 millimetres, where the molecule is broken. The rings from number 18 on lie above it.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 30), (0, 1800), (1.6, 1.2, 12.9, 6.7))
    across(c, f, (0, 5, 10, 15, 20, 25), "number of the rung")
    upright(c, f, (0, 500, 1000, 1500), "height on the ladder, mm")
    height, steps = [0.0], 0
    while FIRST - LESS * steps > 0:
        height.append(height[-1] + FIRST - LESS * steps)
        steps += 1
    assert steps == 28 and round(height[-1]) == 1644 and round(height[17]) == 1391 and round(height[18]) == 1435
    c.segment(f(0, 1430), f(30, 1430), color=RIGHT, width=1.4, dash="dashed")
    say(c, *(f(0.4, 1430) + (0, 0.28)), "the molecule is broken: 1430 mm", color=RIGHT)
    for n, h in enumerate(height):
        if n > 4:
            c.circle(f(n, h), 0.08, color=SHAKE, width=0.9, fill="white", layer=MARK)
    c.circle(f(0, 0), 0.08, color="ink", width=0.5, fill="ink", layer=MARK)
    for n, p in enumerate(places("HCl")):
        c.circle(f(n + 1, p / 25), 0.09, color="ink", width=0.5, fill="ink", layer=MARK)
    say(c, *f(4.8, 330), "four measured rungs")
    say(c, *f(15.8, 1130), "built with the rule of 4.2 mm", color=SHAKE)
    say(c, *(f(28, height[-1]) + (0, 0.3)), "1644", pos="center", color=SHAKE)
    says(c, 6.4, 0.25, "calculated, but for the dots")
