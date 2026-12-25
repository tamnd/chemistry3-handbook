"""O2, back matter, fig:o2-sheet-to-print. The big sheet with the left half of each line, and room for the word and the product."""

from _o2 import page, tint
from _o2_01 import say
from _o2_sheet import COLUMNS, LINES, ROW, arrow, cage, ce

from chb.figlib import FULL, figure

H = 3.6


@figure("o2-00-sheet-to-print", size=(FULL, H), aspect="auto", kind="structure",
        alt="A sheet with 24 numbered places in three columns of eight. Each place has a start and a partner in its first line. In its second line stand an arrow, a line for the product and an empty yellow box for the word. "
            "Left are the places 1 to 8, from aldehyde and water to hydride and ketone; in the middle 9 to 16, from a carbon-metal reagent to amide and water; right 17 to 24, from a ketone to diester, base and enone.")
def to_print(c):
    page(c, FULL, H)
    for col, (x0, x1) in enumerate(COLUMNS):
        for row in range(8):
            k = 8 * col + row + 1
            start, partner, _ = LINES[k]
            y1 = 9.1 - ROW * row
            y0 = y1 - ROW
            c.rounded_rect(x0 + 0.04, y0 + 0.04, x1 - 0.04, y1 - 0.04, 0.08, color="muted", width=0.6, fill="white")
            cage(c, x0 + 0.33, y1 - 0.33, k)
            down = y0 + 0.32
            say(c, x0 + 0.65, y1 - 0.33, ce(start) + (" + " + ce(partner) if partner else ""), "ink", "right")
            arrow(c, x0 + 0.15, down, balance=k == 17)
            c.segment((x0 + 0.72, down - 0.15), (x1 - 1.05, down - 0.15), color="muted", width=0.6)
            c.rounded_rect(x1 - 0.95, down - 0.2, x1 - 0.12, down + 0.2, 0.05, color="muted", width=0.8, fill=tint("#E3C440", 0.85))
