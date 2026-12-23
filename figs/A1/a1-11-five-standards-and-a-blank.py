"""A1, Chapter 11, fig:cal-five-standards. The blank, five standards and the sample between two of them."""

from _a1_11 import A, A0, ANALYTE, B, C, STRUT, cell, page, yellow

from chb.figlib import FULL, figure

COLOURS = "real"
SAMPLE = 0.231
AT = (SAMPLE - A0) / B
assert round(AT, 1) == 4.6


@figure("a1-11-five-standards-and-a-blank", size=(FULL, 2.25), aspect="auto", kind="drawing",
        alt="A line with marks from 0 to 10 milligrams per litre. Over the marks 0, 2, 4, 6, 8 and 10 stand six small cells, from clear like water to deep yellow, with their readings from "
            "0.001 to 0.501. Below the line, between 4 and 6, stands the cell of the sample with a question mark and the reading 0.231.")
def glasses(c):
    page(c, FULL, 2.25)
    x = lambda v: 1.9 + 1.06 * v
    c.arrow((1.2, 2.75), (13.2, 2.75), color="ink", width=1.0)
    for v, a in zip(C, A, strict=True):
        c.segment((x(v), 2.65), (x(v), 2.85), color="ink", width=1.0)
        cell(c, x(v) - 0.42, 3.05, 0.84, 1.5, yellow(v))
        c.text((x(v), 2.35), str(v))
        c.text((x(v), 4.9), STRUT + f"{a:.3f}", color=ANALYTE)
    c.text((0.1, 5.4), STRUT + "signal", pos="right", color=ANALYTE)
    c.text((x(0), 5.4), STRUT + "blank", color="mutedtext")
    c.text((x(6), 5.4), STRUT + "five standards", color="mutedtext")
    c.text((13.35, 2.0), STRUT + "mg/L", pos="left", color="mutedtext")
    cell(c, x(AT) - 0.42, 0.2, 0.84, 1.5, yellow(AT))
    c.text((x(AT), 0.8), r"\textbf{?}")
    c.arrow((x(AT), 1.85), (x(AT), 2.6), color=ANALYTE, width=1.8)
    c.text((x(AT) + 0.65, 1.25), STRUT + "the sample", pos="right")
    c.text((x(AT) + 0.65, 0.65), STRUT + "0.231", pos="right", color=ANALYTE)
