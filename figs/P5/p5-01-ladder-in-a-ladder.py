"""P5, Chapter 1, fig:wlt-ladder-in-a-ladder. Three ladders of carbon monoxide. The still picture of the moving figure."""

from _p5_01 import BACK, CO, EV, FULL, JUMP, JUMP_CO, LOSE_CO, LOST, SHAKE, TURN, Frame, figure, page, say, says, tint

H = 3.5
HIGH = 180000.0                                                     # the height of the left window as a wavenumber; the others are 30 and 500 times lower


@figure("p5-01-ladder-in-a-ladder", size=(FULL, H), kind="graph",
        alt="Three windows side by side. Left, two states of the electrons, 64,750 waves for each centimetre apart. Middle, the lowest part of it thirty times larger, with three steps of shaking, about 2143 apart. Right, the lowest part of this five hundred times larger, with three steps of turning at 0, 3.8 and 11.5.")
def draw(c):
    page(c, FULL, H)
    turning = [CO.b() * j * (j + 1) for j in range(3)]
    ladders = ((HIGH, [0, JUMP_CO], JUMP, "electrons", ("0", "64,750")), (HIGH / 30, [CO.step(v) if v else 0 for v in range(3)], SHAKE, "shaking", ("0", "2143", "4260")),
               (HIGH / 15000, turning, TURN, "turning", ("0", "3.8", "11.5")))
    assert abs(turning[2] - 11.53) < 0.02 and abs(CO.step(2) - 4260) < 1
    for k, (high, places, colour, name, words) in enumerate(ladders):
        x = 0.3 + 4.75 * k
        f = Frame(c, (0, 1), (0, high), (x, 1.15, x + 3.1, 7.35))
        c.polygon([f(0, 0) - (0, 0.15), f(1, 0) - (0, 0.15), f(1, high), f(0, high)], color="muted", width=0.6, fill=tint(colour, 0.94), layer=BACK)
        if k == 0:
            edge = LOSE_CO * EV
            c.polygon([f(0, edge), f(1, edge), f(1, high), f(0, high)], color=LOST, width=0.4, fill=tint(LOST, 0.75), layer=BACK)
            say(c, *f(0.5, (edge + high) / 2), "one electron is gone", pos="center", color="ink", size="footnotesize")
        for place, number in zip(places, words, strict=True):
            c.segment(f(0.08, place), f(0.62, place), color=colour, width=1.6)
            say(c, *f(0.65, place), number, color=colour, size="footnotesize")
        c.arrow(f(0.3, places[0]), f(0.3, places[1]), color=colour, width=1.2, dash=("dotted", "dashed", "solid")[k])
        say(c, x, 7.75, name, color=colour, size="normalsize")
        if k < 2:
            small = high / (30, 500)[k]
            for a, b in ((-0.15, 1.0), (small, 7.35)):
                y = f(0, 0)[1] - 0.15 if a < 0 else f(0, small)[1]
                c.segment((x + 3.1, y), (x + 4.75, b), color="muted", width=0.7, dash="dashed")
            say(c, x + 3.95, 7.75, f"{(30, 500)[k]} times", pos="center", color="mutedtext", size="footnotesize")
    say(c, 0.3, 0.35, r"energy above the lowest state, $\text{cm}^{-1}$", color="mutedtext")
    says(c, 13.4, 0.35, "computed")
