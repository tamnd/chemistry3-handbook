"""Q1, Chapter 4, fig:vib-frequency-over-number. The first eight lines of CO, each divided by J + 1, in MHz."""

from _q1_04 import GREY, INK, KINETIC, LINES, MOST, TOTAL, frame, page, text

from chb.figlib import figure

H = 2.7
VALUES = [(u, f / u) for u, f in LINES[:8]]
assert round(VALUES[-1][1], 1) == 115225.0 and round(1e4 * (1 - VALUES[-1][1] / VALUES[0][1])) == 4


@figure("q1-04-frequency-over-number", size=(MOST, H), kind="graph",
        alt="Eight points against J + 1 on a scale from 115,220 to 115,280 megahertz. They fall from 115,271.2 to 115,225.0, slowly at first and then faster. A dashed flat line at 115,271.2 is the rigid molecule.")
def fall(c):
    page(c, MOST, H)
    f = frame(c, (0, 9), (115215, 115282), (2.0, 0.95, 10.8, 5.85))
    f.axes("J+1", r"\nu/(J+1)", "", r"\mathrm{MHz}", xticks=tuple(range(1, 9)), yticks=(115220, 115240, 115260, 115280), yticklabels=["115{,}220", "115{,}240", "115{,}260", "115{,}280"], over=(0.15, 0.25))
    c.segment(f(0, VALUES[0][1]), f(9, VALUES[0][1]), color=GREY, width=1.3, dash="dashed")
    text(c, *f(6.4, VALUES[0][1]), "rigid molecule", GREY, "above", gap=3)
    c.path([f(u, v) for u, v in VALUES], color=TOTAL, width=0.6)
    for u, v in VALUES:
        c.circle(f(u, v), 0.09, n=30, color=TOTAL, fill=TOTAL)
    c.arrow(f(8, VALUES[0][1] - 1), f(8, VALUES[-1][1] + 2.5), color=KINETIC, width=1.0)
    text(c, *f(8, 115248), "46 MHz", KINETIC, "right", gap=3)
    text(c, *f(3.4, 115240), "carbon monoxide", INK)
