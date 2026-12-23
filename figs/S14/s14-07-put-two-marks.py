"""S14, Chapter 7, fig:rng-put-two-marks. The first mark is at the top, and five places are open for the second one. The moving
figure is interactive/put-two-marks."""

from _s14 import page
from _s14_07 import FORM, ring

from chb.figlib import FULL, figure, tint

ROWS = ((2, "2 or 6", "ortho"), (3, "3 or 5", "meta"), (4, "4", "para"))


@figure("s14-07-put-two-marks", size=(FULL, 2.1), kind="drawing",
        alt="Left, a large ring of six with the numbers 1 to 6. A dark mark is at 1, and dashed circles show the five free places. Right, three rows: "
            "a second mark at 2 or 6 is ortho, at 3 or 5 it is meta, and at 4 it is para.")
def put(c):
    page(c, FULL, 2.1)
    ring(c, (3.0, 2.65), 1.75, marks={1: "dark"} | dict.fromkeys(range(2, 7), "open"), numbers=True, size=0.26, more=0.55)
    for k, (place, words, form) in enumerate(ROWS):
        y = 4.42 - 1.76 * k
        c.rounded_rect(6.2, y - 0.78, 13.2, y + 0.78, 0.12, color=FORM[form], width=1.6, fill=tint(FORM[form], 0.94))
        ring(c, (7.3, y), 0.55, marks={1: "dark", place: "dark"}, size=0.13)
        c.text((8.5, y), f"second mark at {words}", pos="right", size="small", gap=0)
        c.text((12.2, y), rf"\textit{{{form}}}", color=FORM[form])
