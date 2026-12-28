"""M3, Chapter 13. The end of the two curves with the steel bar that did not break."""

from _m3 import BACK, CRACK, GREY, arrow, dot, line, page, says, words
from _m3_13 import ALU, STEELS, fitted, lives, logs, program, tens

from chb.figlib import FULL, figure


@figure("m3-13-some-have-a-floor", size=(FULL, 3.2), kind="graph",
        alt="Graph of the highest stress against the number of loads from 100,000 to 100 million. The line of the aluminium alloy "
            "goes on down. The line of the steel would reach 310 megapascals after 6.4 million loads, but the bar at 310 "
            "megapascals was still whole after 13.7 million, and an arrow to the right marks it. A dashed level line at 310 "
            "megapascals says: perhaps a floor.")
def views(c):
    page(c, FULL, 3.2)
    at = logs(c, (1.6, 1.6, 12.8, 6.9), (1e5, 1e8), (150, 450), tens(5, 6, 7, 8), (150, 200, 300, 400), "loads until the bar breaks", "highest stress in MPa")
    held = 45000 * program().PSI
    (a, b), (a2, b2) = fitted("SAE 4130"), fitted("24S-T3")
    says_line = program().life(held, (a, b))
    assert round(says_line / 1e6, 1) == 6.4 and round(held) == 310
    line(c, at, [(n, a * n**b) for n in (1e5, 2.2e7)], colour=STEELS, width=1.6)
    line(c, at, [(n, a2 * n**b2) for n in (1e5, 2.2e6)], colour=ALU, width=1.6)
    for alloy, col in (("24S-T3", ALU), ("SAE 4130", STEELS)):
        for q in lives(alloy):
            if q[0] > 1e5:
                dot(c, *at(*q), colour=col, r=0.1)
    x, y = at(13657000, held)
    c.segment((at(1e5, held)[0], y), (at(1e8, held)[0], y), color=STEELS, width=1.0, dash="dashed", layer=BACK)
    dot(c, x, y, colour=CRACK, r=0.11)
    arrow(c, x + 0.12, y, x + 1.1, y, colour=CRACK, width=2.0)
    words(c, x + 1.0, y + 0.55, ["13.7 million:", "still whole"], colour=CRACK, line=0.4)
    words(c, *at(4.6e5, 428), "steel", pos="right", colour=STEELS)
    words(c, *at(1.4e5, 170), "aluminium alloy", pos="right", colour=ALU)
    c.segment(at(says_line, held), at(says_line, 278), color=GREY, width=0.9)
    words(c, *at(says_line, 248), ["the line says:", "breaks at 6.4 million"], colour="mutedtext")
    says(c, 13.3, 0.25, "measured; the lines are fitted")
