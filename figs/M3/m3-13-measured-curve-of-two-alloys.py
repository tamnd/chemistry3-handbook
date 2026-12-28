"""M3, Chapter 13. The measured lives of nine bars of two alloys on axes with powers of ten."""

from _m3 import dot, line, page, says, words
from _m3_13 import ALU, STEELS, fitted, lives, logs, program, tens

from chb.figlib import FULL, figure


@figure("m3-13-measured-curve-of-two-alloys", size=(FULL, 3.5), kind="graph",
        alt="Graph of the highest stress against the number of loads, both with powers of ten. Four points of the aluminium alloy "
            "24S-T3 fall from 345 megapascals at 13,100 loads to 172 at 1.17 million. Five points of the steel SAE 4130 fall from "
            "517 megapascals at 8,400 loads to 328 at 3.87 million. A straight line runs through each set, and that of the steel is "
            "less steep.")
def views(c):
    page(c, FULL, 3.5)
    at = logs(c, (1.6, 1.6, 12.7, 7.6), (3e3, 1e7), (150, 600), tens(4, 5, 6, 7), (150, 200, 300, 400, 600), "loads until the bar breaks", "highest stress in MPa")
    for alloy, col in (("24S-T3", ALU), ("SAE 4130", STEELS)):
        p = lives(alloy)
        (a, b) = fitted(alloy)
        line(c, at, [(n, a * n**b) for n in (4.5e3, min(7e6, program().life(152, (a, b))))], colour=col, width=1.6)
        for q in p:
            dot(c, *at(*q), colour=col, r=0.1)
    assert [n for n, _ in lives("24S-T3")] == [13100, 53000, 305700, 1169000] and len(lives("SAE 4130")) == 5
    words(c, *at(1.7e6, 436), "steel, SAE 4130", colour=STEELS)
    words(c, *at(2.2e4, 230), "aluminium alloy, 24S-T3", colour=ALU)
    u, v = at(13100, lives("24S-T3")[0][1])
    words(c, u + 0.1, v - 0.35, "13,100", pos="left", colour=ALU)
    u, v = at(1169000, lives("24S-T3")[3][1])
    words(c, u, v + 0.42, "1.17 million", pos="right", colour=ALU)
    says(c, 13.3, 0.25, "measured; the lines are fitted")
