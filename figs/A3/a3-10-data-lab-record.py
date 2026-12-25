"""A3, Chapter 10: data lab record."""

from _a3_10 import INK, RECORD, page, table, words
from chb.figlib import FULL, figure


@figure("a3-10-data-lab-record", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="A sheet with three lists of peaks, soft, middle and strong, each with mass over charge and height. Below are three "
            "empty lines for the losses from 195 to 138, from 138 to 110 and from 138 to 123.")
def data_lab_record(c):
    page(c, FULL, 3.55)
    for k, (e, t) in enumerate(((30, "soft"), (60, "middle"), (90, "strong"))):
        x = 0.25 + 4.45 * k
        rows = [[t + ": $m/z$", "height"]] + [[f"{m:.4f}", str(h)] for m, h in sorted(RECORD[e], reverse=True) if h >= 10]
        table(c, x, 8.85, [2.5, 1.6], rows, row=0.44)
    for k, t in enumerate(("from 195 to 138", "from 138 to 110", "from 138 to 123")):
        y = 1.95 - 0.62 * k
        words(c, 0.4, y, t, pos="right")
        words(c, 3.6, y, "loss", "mutedtext", "right")
        c.segment((4.4, y - 0.2), (7.0, y - 0.2), color=INK, width=0.8)
        words(c, 7.4, y, "formula", "mutedtext", "right")
        c.segment((8.8, y - 0.2), (13.1, y - 0.2), color=INK, width=0.8)
