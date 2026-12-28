"""B3, Chapter 6, fig:trx-three-views. A cell with dots of light, the bubble with its message, and the time for 1431 letters at 50 letters in a second (BioNumbers: 40 to 80)."""

from _b3 import GREY, page, tint
from _b3_01 import panel, words
from _b3_06 import RNA, lane, polymerase
from _b3_strand import end
from chb.figlib import FULL, figure


@figure("b3-06-three-views-transcription", size=(FULL, 2.4), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a dark field with a cell, and in the cell some dots of light. The molecules: two strands of DNA that part in the middle, a machine around the open part, and a purple thread that comes out of it. On paper: 1431 letters divided by 50 letters in a second make 29 seconds.")
def three_views(c):
    page(c, FULL, 2.4)
    for a, b, title in ((0.1, 3.8, "for the eye"), (4.0, 9.4, "the molecules"), (9.6, 13.45, "on paper")):
        panel(c, a, 0.15, b, 5.95, GREY, 0.96)
        words(c, (a + b) / 2, 5.55, title)
    c.rounded_rect(0.35, 1.1, 3.55, 5.0, 0.1, fill="#111827", color=None)
    c.rounded_rect(0.75, 2.35, 3.15, 3.75, 0.6, fill="#263244", color="#64748B", width=1.0)
    for x, y in ((1.2, 3.2), (1.7, 2.7), (2.1, 3.35), (2.75, 2.9)):
        c.circle((x, y), 0.17, fill="#3F6B52", color=None)
        c.circle((x, y), 0.08, fill="#A7F3D0", color=None)
    words(c, 1.95, 0.65, "each dot a message")
    polymerase(c, 6.9, 2.75, 2.7, 2.1)
    lane(c, 4.35, 9.05, 2.7, (5.75, 8.05), (6.15, 7.6), wide=0.6, tail=(-1.0, 1.55))
    end(c, 5.15, 4.25, "5", "left")
    words(c, 5.35, 4.65, "message", "right", RNA)
    words(c, 6.7, 0.65, "a bubble that walks")
    words(c, 11.5, 4.45, "1431 letters")
    c.segment((10.1, 4.05), (12.95, 4.05), color="ink", width=1.0)
    words(c, 11.5, 3.6, "50 letters in a second")
    words(c, 11.5, 2.7, "= 29 seconds")
    words(c, 11.5, 0.65, "one gene, one copy")
    _ = tint
