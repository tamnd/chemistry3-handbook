"""B2, Chapter 11, fig:mtc-opening. What everybody looked for between the chain and the ATP."""

from _b2_11 import ELECTRON, GIBBS, GREY, WRONG, adp, atp, bend, electron, machine, page, phosphate, say, wall
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-11-opening-missing-molecule", size=(FULL, H), kind="drawing",
        alt="Left, a stairway goes down in four steps, and two blue electrons fall on it from NADH to oxygen. Right, an arrow climbs from ADP and "
            "phosphate up to ATP. Between them stands an empty box with a dashed border and a question mark, with a dashed arrow in and a dashed "
            "arrow out. Under all three runs a pale wall.")
def draw(c):
    page(c, FULL, H)
    wall(c, 0.2, 13.35, 0.55, 1.35)
    machine(c, 1.2, 0.3, 4.0, 1.6, "the chain")
    machine(c, 9.6, 0.3, 12.7, 1.6)
    say(c, 11.15, 0.95, r"\textbf{the ATP maker}")
    steps = [(0.9, 5.7), (1.75, 5.7), (1.75, 4.85), (2.6, 4.85), (2.6, 4.0), (3.45, 4.0), (3.45, 2.75), (4.3, 2.75)]
    c.path(steps, color=ELECTRON, width=2.2)
    for x, y in ((1.2, 5.9), (1.45, 5.9), (2.05, 5.05), (2.3, 5.05), (2.9, 4.2), (3.15, 4.2)):
        electron(c, x, y)
    for a, b in (((1.55, 6.05), (2.05, 5.25)), ((2.4, 5.2), (2.9, 4.4)), ((3.25, 4.35), (3.8, 3.0))):
        bend(c, a, b, 0.14, ELECTRON, 1.2)
    say(c, 1.3, 6.35, "NADH")
    say(c, 3.9, 2.35, "oxygen, water")
    say(c, 3.7, 5.6, "electrons fall", color=ELECTRON)
    c.rounded_rect(5.55, 2.95, 8.0, 5.05, 0.2, fill="white", color=WRONG, width=1.6, dash="dashed")
    say(c, 6.78, 4.0, "?", color=WRONG, size="Huge")
    say(c, 6.78, 5.5, r"the molecule \textbf{X}", color=WRONG)
    say(c, 6.78, 2.5, "nobody found it", color="mutedtext")
    c.arrow((4.45, 4.0), (5.4, 4.0), color=GREY, width=1.6, dash="dashed")
    c.arrow((8.15, 4.0), (9.1, 4.0), color=GREY, width=1.6, dash="dashed")
    adp(c, 9.75, 3.0, 0.36, "")
    phosphate(c, 10.45, 2.9, 0.11, "")
    say(c, 10.1, 2.35, "ADP and phosphate")
    c.arrow((10.55, 3.4), (11.55, 5.0), color=GIBBS, width=2.4)
    atp(c, 12.05, 5.35, 0.42, "")
    say(c, 12.05, 6.1, "ATP")
    say(c, 11.35, 3.95, "ATP is made", "right", GIBBS)
