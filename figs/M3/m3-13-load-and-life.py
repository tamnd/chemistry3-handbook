"""M3, Chapter 13. Reading a life at 200 MPa from the lines of two alloys."""

from _m3 import CRACK, line, page, panel, ring, says, words
from _m3_13 import ALU, STEELS, counter, fitted, logs, program

from chb.figlib import FULL, figure


@figure("m3-13-load-and-life", size=(FULL, 3.4), kind="graph",
        alt="The two fitted lines of the fatigue curves. A level line at 200 megapascals meets the line of the aluminium alloy at "
            "419,000 loads. The line of the steel stays above 200 megapascals everywhere in the picture. A panel gives the two "
            "answers: 419,000 loads for the aluminium alloy, and no number for the steel, because no steel bar was tested so low.")
def views(c):
    page(c, FULL, 3.4)
    S = 200
    at = logs(c, (1.6, 1.6, 8.9, 7.2), (3e3, 1e7), (150, 600), [(4, "$10^4$"), (5, "$10^5$"), (6, "$10^6$"), (7, "$10^7$")], (150, 200, 300, 400, 600), "loads until the bar breaks", "highest stress in MPa")
    for alloy, col in (("24S-T3", ALU), ("SAE 4130", STEELS)):
        a, b = fitted(alloy)
        line(c, at, [(n, a * n**b) for n in (4.5e3, min(7e6, program().life(152, (a, b))))], colour=col, width=2.0)
    n = program().life(S, fitted("24S-T3"))
    assert round(n, -3) == 419000
    c.segment(at(3e3, S), at(n, S), color=CRACK, width=1.8)
    c.segment(at(n, S), at(n, 150), color=CRACK, width=1.8, dash="dashed")
    ring(c, *at(n, S), colour=CRACK, r=0.12)
    words(c, *at(1.1e6, 440), "steel", colour=STEELS)
    words(c, *at(2.4e4, 235), "aluminium alloy", colour=ALU)
    panel(c, 9.5, 1.0, 13.2, 7.7)
    words(c, 11.35, 7.2, r"\textbf{200 MPa}", colour=CRACK)
    words(c, 11.35, 6.3, ["aluminium alloy:"], colour=ALU)
    counter(c, 11.35, 5.65, "419,000", w=2.0)
    words(c, 11.35, 5.0, "loads")
    c.segment((9.8, 4.45), (12.9, 4.45), color="light", width=1.0)
    words(c, 11.35, 3.95, "steel:", colour=STEELS)
    words(c, 11.35, 2.65, ["no number: no bar", "of this series was", "tested so low"])
    says(c, 13.3, 0.25, "computed from measured lives")
