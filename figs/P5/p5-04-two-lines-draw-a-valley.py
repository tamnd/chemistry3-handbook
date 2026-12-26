"""P5, Chapter 4, fig:shk-two-lines-valley. The distance of the second line from twice the first gives the depth of the valley.
The moving figure is interactive/two-lines-draw-a-valley."""

from _p5_04 import (
    FULL,
    GREY,
    KJ,
    SHAKE,
    TURN,
    Frame,
    Valley,
    across,
    figure,
    math,
    page,
    rung,
    say,
    says,
    upright,
    valley,
)

H = 3.1
ONE = 2886


@figure("p5-04-two-lines-draw-a-valley", size=(FULL, H), kind="graph",
        alt="Left, three little spectra with a first line at 2886 and a second line that stays 70, 104 or 200 per centimetre below twice the first. Right, the three valleys that follow. With 70 the valley is deep, 729 kilojoules per mole, with 104 it is 497, with 200 it is only 267.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (60, 360), (0, 68000), (6.6, 1.2, 12.0, 6.7))
    across(c, f, (100, 200, 300), "length of the bond, pm")
    upright(c, f, (0, 20000, 40000, 60000), "energy, cm⁻¹", form="{:,}")
    for k, (gap, colour, dash) in enumerate(((70, GREY, "dashed"), (104, SHAKE, "solid"), (200, TURN, "dotted"))):
        h = valley("HCl") if gap == 104 else Valley(ONE + gap, gap / 2, 0.97959, 127.46)
        left = h.rest - math.log(1 + math.sqrt(66000 / h.depth)) / h.a
        f.curve(h, left, 360, color=colour, width=1.7, dash=dash)
        energy = (h.depth - rung(h.w, h.x, 0)) * KJ
        assert round(energy) in (729, 497, 267), energy
        say(c, *(f(360, h(360)) + (0.12, 0)), f"{energy:.0f}", size="normalsize", color=colour)
        y = 5.2 - 1.75 * k
        c.segment((0.4, y), (5.2, y), width=0.9)
        for at, long in ((1.4, 0.75), (4.3 - gap / 90, 0.5)):
            c.segment((at, y), (at, y + long), color=colour, width=2.2, dash="solid")
        c.segment((4.3, y - 0.1), (4.3, y + 0.95), color=GREY, width=0.8, dash="dotted")
        say(c, 1.4, y - 0.3, str(ONE), pos="center")
        say(c, 4.3 - gap / 180, y - 0.3, f"{gap} below", pos="center", color=colour)
    say(c, 4.3, 6.45, "twice the first", pos="center", color="mutedtext")
    say(c, 1.4, 6.45, "first line", pos="center", color="mutedtext")
    say(c, 13.35, 6.9, "kJ/mol", pos="left", color="mutedtext")
    says(c, 6.4, 0.25, "calculated, the distances drawn larger")
