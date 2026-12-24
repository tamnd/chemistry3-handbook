"""I2, Chapter 8, fig:mlo-same-gap. The two shelves of the crystal field and the same two shelves in the ladder."""

from _i2 import shelves
from _i2_08 import FLOOR, GREY, ladder, page, span, tie
from chb.figlib import FULL, figure


@figure("i2-08-same-gap-new-reason", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Left the crystal field: two shelves, three below and two above, with the gap, words: charges push. Right the ladder: the same three and two levels in a frame, the gap between them, and six filled levels far below, "
            "words: overlap pushes the upper two. The three t2g levels are drawn at the same height on both sides.")
def same_gap_new_reason(c):
    page(c, FULL, 2.9)
    y, k = 1.35, 1.5
    low, top = y + k * 2.1, y + k * 3.1
    shelves(c, 2.9, low, top - low, 3, label=r"\Delta_\mathrm{o}", side=0.5, w=0.5)
    high = ladder(c, 9.2, y, 15, k=k, floors=range(5), w=0.5, side=0.38)
    span(c, 7.9, high[3], high[4], r"\Delta_\mathrm{o}", side="left")
    c.rounded_rect(8.15, low - 0.3, 11.0, top + 0.5, 0.12, color=GREY, width=0.9)
    c.rounded_rect(1.1, low - 0.3, 5.0, top + 0.5, 0.12, color=GREY, width=0.9)
    tie(c, (5.0, (low + top) / 2 + 0.1), (7.2, (low + top) / 2 + 0.1), hue=GREY)
    c.text((6.1, (low + top) / 2 + 0.35), "the same five", gap=0, color="muted")
    c.text((2.9, 0.75), r"\strut \textbf{crystal field}", gap=0)
    c.text((2.9, 0.28), r"\strut charges push up", gap=0, color="muted")
    c.text((9.2, 0.75), r"\strut \textbf{ligand field}", gap=0)
    c.text((9.2, 0.28), r"\strut a node against each ligand lifts the upper two", gap=0, color="muted")
    c.text((11.2, y + k * 0.42), r"\strut 12 electrons", pos="right", gap=0, color=FLOOR)
    c.text((2.9, y + k * 0.42), r"\strut (nothing here)", gap=0, color="muted")
