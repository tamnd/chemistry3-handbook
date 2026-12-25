"""P5, Chapter 8, fig:fcp-wrong. The wrong arrow from floor to floor, and the right one."""

from _p5_08 import FULL, JUMP, RIGHT, TURN, WRONG, Frame, W, cross, figure, hook, morse, np, page, say, says, spring, tint

H = 2.85


@figure("p5-08-wrong-valley-to-valley", size=(FULL, H), kind="energy-profile",
        alt="The same two valleys twice, the upper one further to the right. Left, with a red cross: the arrow leans from the floor of the lower valley to the floor of the upper one. Right, with a hook: the arrow goes straight up from the cloud in the lower valley to the inner wall of the upper one.")
def draw(c):
    page(c, FULL, H)
    for k in range(2):
        left = 0.4 + 6.7 * k
        f = Frame(c, (0, 10), (0, 10), (left, 0.95, left + 6.0, 6.2))
        x = np.linspace(0, 10, 400)
        for u, colour in ((0.6 + morse(x, 3.4, 3.0, 0.5), "ink"), (5.4 + morse(x, 3.6, 4.9, 0.38), JUMP)):
            keep = u < 9.9
            c.path([f(a, b) for a, b in zip(x[keep], u[keep], strict=True)], color=colour, width=1.5)
        t = np.linspace(1.75, 4.25, 100)
        c.path([f(a, 0.95 + 2.3 * b) for a, b in zip(t, spring(0, (t - 3.0) / 0.42) ** 2, strict=True)], closed=True, color=TURN, width=0.9, fill=tint(TURN, 0.7))
        top = 5.4 + float(morse(3.0, 3.6, 4.9, 0.38))
        c.arrow(f(3.0, 1.0), f(4.9, 5.4) if k == 0 else f(3.0, top), color=WRONG if k == 0 else RIGHT, width=1.8, dash="dashed" if k == 0 else "solid")
        if k == 0:
            c.arrow(f(3.0, 0.15), f(4.9, 0.15), color=WRONG, width=1.2)
            say(c, *(f(5.1, 0.15)), "the nuclei would move", color=WRONG)
        else:
            say(c, *(f(3.6, 0.15)), "the nuclei stay", color=RIGHT)
        (cross if k == 0 else hook)(c, left + 0.4, 6.75)
        say(c, left + 0.85, 6.75, "from floor to floor" if k == 0 else "straight up")
    say(c, 0.4, 0.4, "length of the bond grows to the right", color="mutedtext")
    says(c, W - 0.3, 0.4, "drawn from invented valleys")
