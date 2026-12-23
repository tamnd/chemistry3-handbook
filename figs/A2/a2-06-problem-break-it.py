"""A2, Chapter 6, fig:cnm-verdict. An invented report with a stamp, beside the seven measured lines of file 2 of the opening."""

from _a2 import GREY, page, tint
from _a2_06 import FILE2, even, tags, words
from _a2_evidence import stamp

from chb.figlib import FULL, figure

H = 2.95
REPORT = ("Report (invented)", "molecular ion: 148.0883", "seven lines, so seven carbon atoms", r"formula: C$_7$H$_{16}$O$_3$")


@figure("a2-06-problem-break-it", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Above, a report: molecular ion 148.0883, seven lines so seven carbon atoms, formula C7H16O3, with the stamp: case closed. Below, its file: seven lines of one height at 192.1, 156.4, 134.7, 130.1, 127.3, 34.6 and 23.8 ppm.")
def verdict(c):
    page(c, FULL, H)
    c.rounded_rect(0.4, 4.35, 13.06, 7.3, 0.1, color=GREY, width=1.0, fill=tint(GREY, 0.95))
    for k, t in enumerate(REPORT):
        words(c, 0.75, 6.85 - 0.65 * k, rf"\textbf{{{t}}}" if k == 0 else t, pos="right", gap=0)
    stamp(c, 11.0, 5.0, "case closed", w=2.7)
    s = even(c, (0.4, 13.06, 1.15, 2.7), FILE2, 0.9, mark=False)
    tags(s, FILE2, 0.9, [f"{v:.1f}" for v in FILE2], up=0.65)
