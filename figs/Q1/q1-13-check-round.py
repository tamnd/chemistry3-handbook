"""Q1, Chapter 13, fig:scf-check-round. A page of a notebook with a mistake: two elements of P have changed places."""
from _q1_13 import CARD, FULL, ONE, SECOND, TOTAL, page

from chb.figlib import figure

P11, P12, P22 = 1.334, 0.200, 0.517


@figure("q1-13-check-round", size=(5.0, 1.8), kind="drawing",
        alt="A page of a squared notebook with the head round 3 for HeH plus. On it: P eleven equals 1.334, P twelve equals 0.200, P twenty-two equals 0.517, and the overlap S equals 0.4508. After the word check stands an empty line.")
def notebook(c):
    page(c, 5.0, 1.8)
    assert FULL and [round(x, 3) for x in SECOND[3]] == [P11, P22, P12] and round(P11 + 2 * P12 * CARD["S"] + P22, 2) == 2.03
    c.rounded_rect(1.2, 0.1, 11.5, 4.45, 0.1, color="muted", fill="white", width=0.9)
    for i in range(1, 9):
        c.segment((1.2, 0.1 + 0.48 * i), (11.5, 0.1 + 0.48 * i), color="#D5E3F5", width=0.6)
    for i in range(1, 21):
        c.segment((1.2 + 0.49 * i, 0.1), (1.2 + 0.49 * i, 4.45), color="#D5E3F5", width=0.6)
    c.segment((2.2, 0.1), (2.2, 4.45), color="#E8A0A0", width=0.9)
    c.text((2.5, 3.95), r"\textit{Round 3 for} $\mathrm{HeH}^+$", pos="right", gap=0, color=ONE)
    for i, (name, value) in enumerate((("P_{11}", P11), ("P_{12}", P12), ("P_{22}", P22))):
        c.label((2.5, 3.2 - 0.6 * i), rf"{name} = {value:.3f}", pos="right", gap=0, color=ONE)
    c.label((7.0, 3.2), "S = 0.4508", pos="right", gap=0, color=ONE)
    c.text((2.5, 0.95), r"\textit{check}", pos="right", gap=0, color=ONE)
    c.segment((4.2, 0.8), (10.8, 0.8), color=TOTAL, width=0.7, dash="dotted")
