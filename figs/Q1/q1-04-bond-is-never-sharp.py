"""Q1, Chapter 4, fig:vib-bond-is-never-sharp. The chance of each distance in H2 and in D2 in the lowest state, for a perfect spring around 74.1 pm."""

from _q1_04 import GREY, INK, MOST, SQUARE, atom, frame, math, page, spread, text, under

from chb.figlib import figure

COLOURS = "real"
H = 2.7
MID = 74.1
HY, DE = spread("H2"), spread("D2")
bell = lambda x, s: 100 * math.exp(-(x - MID) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))
assert round(HY, 2) == 8.72 and round(DE, 2) == 7.33


@figure("q1-04-bond-is-never-sharp", size=(MOST, H), kind="graph",
        alt="Two bell curves around 74.1 picometres over a scale from 40 to 110. The curve of D2 is higher and narrower, with a spread of 7.33 picometres. The curve of H2 is lower and wider, with a spread of 8.72.")
def clouds(c):
    page(c, MOST, H)
    f = frame(c, (40, 110), (0, 6), (1.15, 0.95, 10.9, 5.95))
    f.axes("R", r"\mathrm{chance}", r"\mathrm{pm}", r"\mathrm{\%\ per\ pm}", xticks=(40, 50, 60, 70, 80, 90, 100, 110), yticks=(0, 2, 4, 6), over=(0.15, 0.25))
    under(c, f, lambda x: bell(x, HY), 40, 110)
    f.curve(lambda x: bell(x, HY), 40, 110, color=SQUARE, width=1.9)
    f.curve(lambda x: bell(x, DE), 40, 110, color=GREY, width=1.9, dash="dashed")
    c.segment(f(MID, 0), f(MID, 5.8), color=INK, width=0.6)
    for s, y, col in ((HY, bell(MID + HY, HY), SQUARE), (DE, bell(MID + DE, DE), GREY)):
        c.arrow(f(MID - s, y), f(MID + s, y), color=col, width=1.1, both=True)
    text(c, *f(MID - HY - 0.6, bell(MID + HY, HY)), "8.72 pm to each side", SQUARE, "left", gap=4)
    text(c, *f(MID - DE - 0.6, bell(MID + DE, DE)), "7.33 pm to each side", GREY, "left", gap=4)
    for y, k, col, words in ((5.2, "H", SQUARE, "$\\mathrm{H_2}$: full line"), (4.4, "D", GREY, "$\\mathrm{D_2}$: dashed line")):
        x, h = f(88, y)
        c.segment((x, h), (x + 0.55, h), color=INK, width=1.8)
        atom(c, x, h, 0.2, k)
        atom(c, x + 0.55, h, 0.2, k)
        text(c, x + 0.85, h, words, col, "right", gap=0)
