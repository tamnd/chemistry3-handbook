"""P5, Chapter 1, fig:wlt-three-views-of-a-missing-line. The machine, the molecule and the levels."""

from _p5_01 import BACK, FULL, GREY, SHAKE, figure, levels, molecule, page, photon, say, tint

H = 2.35


@figure("p5-01-three-views-of-a-missing-line", size=(FULL, H), kind="drawing",
        alt="Three views of one gap. Left, a light strip with one dark line, and below it a curve that goes down at the same place. Middle, a resting molecule of carbon monoxide, a photon, and then the same molecule shaking. Right, two levels with one orange arrow from the lower to the upper one.")
def draw(c):
    page(c, FULL, H)
    for x, words in ((0.1, "what the machine sees"), (4.9, "what the molecule does"), (9.9, "the states and the step")):
        say(c, x, 5.65, words, color="mutedtext")
    c.polygon([(0.1, 3.7), (3.9, 3.7), (3.9, 4.7), (0.1, 4.7)], color=GREY, width=0.8, fill=tint(GREY, 0.75), layer=BACK)
    c.segment((2.3, 3.7), (2.3, 4.7), color="ink", width=2.6)
    c.path([(0.1, 2.9), (2.17, 2.9), (2.3, 1.5), (2.43, 2.9), (3.9, 2.9)], color="ink", width=1.3)
    c.arrow((0.1, 1.2), (3.9, 1.2), width=0.8)
    say(c, 3.9, 0.85, "more energy", pos="left", color="mutedtext")
    c.segment((2.3, 1.2), (2.3, 3.65), color=SHAKE, width=0.8, dash="dashed")
    say(c, 2.3, 0.35, "the gap", pos="center", color=SHAKE)
    molecule(c, 6.0, 4.3)
    say(c, 6.9, 4.3, "before", color="mutedtext")
    photon(c, (4.8, 3.0), (7.1, 3.0), SHAKE, waves=6)
    say(c, 7.25, 3.0, "one packet", color=SHAKE)
    molecule(c, 6.0, 1.6, job="shake")
    say(c, 7.65, 1.6, "after", color="mutedtext")
    levels(c, 10.0, 12.1, 1.3, 4.4, ("lower", "upper"), SHAKE, at=0.45, dash="dashed")
    say(c, 11.1, 2.85, r"$h\nu$", color=SHAKE, size="normalsize")
    say(c, 11.0, 0.35, "the gap is this arrow", pos="center", color=SHAKE)


