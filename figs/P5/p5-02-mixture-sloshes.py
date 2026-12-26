"""P5, Chapter 2, fig:jmp-sloshes. The density of an equal mixture of states 1 and 2 of a box of 1 nm at five moments. The
still picture of the moving figure."""

from _p5_02 import (
    BACK,
    FULL,
    GREY,
    MARK,
    SHAKE,
    UNIT,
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

H = 2.0
TURN = 1e15 / (3 * UNIT)                    # fs for one swing


@figure("p5-02-mixture-sloshes", size=(FULL, H), kind="graph",
        alt="Five graphs of the density in a box, from 0 to 3.67 femtoseconds. The hill is at the left, then flat and wide, then at the right, then flat, then at the left again. A mark for the mean place moves from 0.32 to 0.68 nanometres and back.")
def draw(c):
    page(c, FULL, H)
    for k in range(5):
        x0, phase = 0.3 + 2.68 * k, math.pi * k / 2
        f = Frame(c, (0, 1), (0, 3.2), (x0, 1.45, x0 + 2.1, 3.95))
        walls(c, f)
        c.path([f(0, 0), *(f(i / 80, mixed(1, 2, i / 80, phase)) for i in range(81))], closed=True, color=GREY, width=1.3, fill=tint(GREY, 0.7), layer=BACK)
        x, y = f(0.5 + step(1, 2) * math.cos(phase), 0)
        c.segment(f(0.5, 0), f(0.5, 3.1), color="light", width=0.8, dash="dashed")
        c.polygon([(x, y - 0.06), (x - 0.13, y - 0.32), (x + 0.13, y - 0.32)], color=SHAKE, width=0.6, fill=SHAKE, layer=MARK)
        say(c, x0 + 1.05, 0.85, f"{TURN * k / 4:.2f} fs" if k else "0 fs", pos="center")
        say(c, x0 + 1.05, 4.4, ("mean place left", "middle", "mean place right", "middle", "left again")[k], pos="center", color=SHAKE if k % 2 == 0 else "mutedtext", size="footnotesize")
    says(c, 13.3, 0.3, "calculated for an electron in a box of 1 nm")
