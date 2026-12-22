"""F3, Chapter 1, fig:val-parts-of-a-result. A result cut into its five parts; the last one is still empty."""

from _f3_01 import MEAN, READ, SHEET_MM, tint

from chb.figlib import FULL, figure

BOXES = ((0, 5.0, "thickness of one sheet", "which quantity"),
         (5.3, 11.4, "of this book, pressed by hand", "of what, and how"),
         (11.7, 14.5, "0.0770", "how many"), (14.8, 17.3, "mm", "of which unit"), (17.6, 20.1, "± ?", "how sure"))
assert f"{sum(SHEET_MM) / 4:.4f}" == BOXES[2][2]


@figure("f3-01-parts-of-a-result", size=(FULL, 1.3), kind="drawing",
        alt="Five boxes in a row. The thickness of one sheet: which quantity. Of this book, pressed by two fingers: of what, and how. "
            "0.0770: how many. Millimetres: of which unit. Plus or minus a question mark: how sure.")
def parts_of_a_result(c):
    for a, b, words, question in BOXES:
        empty = "?" in words
        colour = MEAN if empty else READ
        c.polygon([(a, 0), (b, 0), (b, 1.1), (a, 1.1)], color=colour, width=0.9, dash="dashed" if empty else "solid",
                  fill="white" if empty else tint(READ, 0.8))
        c.text(((a + b) / 2, 0.55), words, pos="center")
        c.segment(((a + b) / 2, -0.1), ((a + b) / 2, -0.5), color="muted", width=0.7)
        c.text(((a + b) / 2, -0.9), question, pos="center", color=colour)
