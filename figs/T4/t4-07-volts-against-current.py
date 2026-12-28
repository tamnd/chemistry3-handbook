"""T4, Chapter 7: the voltage against the current for three gaps, the still picture of volts-and-gap."""

from _t4_07 import cell_volts, dot, graph, GREY, page, PER_VOLT, ROUND, SALT_INK, says, SODA_INK, words, WRONG

from chb.figlib import FULL, figure

H = 2.7


@figure("t4-07-volts-against-current", size=(FULL, H), aspect="auto", kind="graph",
        alt="Current for each square metre from 0 to 8 kiloamperes to the right, voltage from 2.0 to 4.0 volts upwards. Three straight lines start at 2.40 volts: without a gap to 3.20 at 8, with 2 millimetres to 3.47, with 4 millimetres to 3.74. A filled dot at 7 kiloamperes and 3.10 volts: a cell of 2014. A dashed line at 2.19 volts: the least.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 8), (2.0, 4.0), (1.5, 1.35, 9.2, 5.8), (0, 1, 2, 3, 4, 5, 6, 7, 8), (2.0, 2.2, 2.4, 2.6, 2.8, 3.0, 3.2, 3.4, 3.6, 3.8, 4.0), r"current for each square metre, kA/m\textsuperscript{2}", "voltage of the cell, V", down=0.75, yl=("2.0", "", "2.4", "", "2.8", "", "3.2", "", "3.6", "", "4.0"))
    c.segment(f(0, 2.19), f(8, 2.19), color=GREY, width=1.2, dash="dashed")
    words(c, 9.4, f(0, 2.19)[1], "the least: 2.19 V", pos="right", colour=GREY)
    for d, ink, text in ((0, SALT_INK, "no gap"), (2, ROUND, "gap of 2 mm"), (4, WRONG, "gap of 4 mm")):
        c.segment(f(0, 2.40), f(8, cell_volts(8, d)), color=ink, width=1.8)
        words(c, 9.4, f(8, cell_volts(8, d))[1], text, pos="right", colour=ink)
    dot(c, *f(7, 3.10), "measured", SALT_INK, 3)
    words(c, f(7, 0)[0], f(0, 2.86)[1], "a cell of 2014")
    says(c, 13.3, 0.35, "model")
