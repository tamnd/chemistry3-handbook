"""O1, Chapter 1, fig:car-candle-label. The label of a candle with four sentences, for a problem. The brand does not exist."""

from _o1_01 import GREY, STRUT, page

from chb.figlib import FULL, figure

COLOURS = "real"
W = round(0.8 * FULL, 2)
SAY = (r"1  100\,\% natural", "2  Free of chemicals", "3  Contains no carbon", "4  Does not catch fire by itself")


@figure("o1-01-problem-candle-label", size=(W, 1.75), aspect="auto", kind="drawing",
        alt="A burning candle in a glass and a paper label beside it. The label says: Quiet Evening. 1, 100 % natural. 2, Free of chemicals. 3, Contains no carbon. 4, Does not catch fire by itself.")
def label(c):
    page(c, W, 1.75)
    x = 2.2
    c.polygon([(x - 0.95, 0.4), (x + 0.95, 0.4), (x + 0.95, 2.2), (x - 0.95, 2.2)], fill="#F3E9C6", color=None)
    c.path([(x - 1.05, 2.95), (x - 1.05, 0.3), (x + 1.05, 0.3), (x + 1.05, 2.95)], color="#64748B", width=1.6)
    c.segment((x, 2.15), (x, 2.55), color="#1F2937", width=1.6)
    c.polygon([(x, 2.45), (x + 0.17, 2.72), (x + 0.12, 3.05), (x, 3.55), (x - 0.12, 3.05), (x - 0.17, 2.72)], fill="#F59E0B", color="#B45309", width=0.7)
    c.polygon([(x, 2.52), (x + 0.07, 2.7), (x, 3.0), (x - 0.07, 2.7)], fill="#FEF3C7", color=None)
    c.polygon([(4.4, 0.3), (10.4, 0.3), (10.4, 4.15), (4.4, 4.15)], fill="#FFFDF5", color=GREY, width=1.0)
    c.text((7.4, 3.65), STRUT + r"\textbf{Quiet Evening}")
    c.segment((4.8, 3.27), (10.0, 3.27), color=GREY, width=0.6)
    for k, t in enumerate(SAY):
        c.text((4.75, 2.85 - 0.62 * k), STRUT + t, pos="right", gap=0)
