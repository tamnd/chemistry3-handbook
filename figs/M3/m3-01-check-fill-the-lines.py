"""M3, Chapter 1, Section 2, check. Three jobs with empty lines."""

# names
from _m3 import GREY, page, rect, says, words
from _m3_01 import table

from chb.figlib import FILL, FULL, figure
# end

H = 2.2
ROWS = ((r"\textbf{function}", ["between foot", "and street"], None, ["pushes the tip back"]),
        (r"\textbf{limit}", ["does not slip", "on a wet stone"], ["bears 250 °C", "on one side"], None),
        (r"\textbf{aim}", None, ["as clear as possible"], None),
        (r"\textbf{free}", None, None, ["wire, number of turns"]))


@figure("m3-01-check-fill-the-lines", size=(FULL, H), kind="drawing", aspect="auto",
        alt="A table with the jobs of the sole of a shoe, the window of an oven and the spring in a pen. Of the lines function, limit, aim and free two are empty for each thing.")
def draw(c):
    page(c, FULL, H)
    xs = [0.25, 2.25, 6.0, 9.75, 13.35]
    ys = [4.85, 3.88, 2.91, 1.94, 0.97]
    for x, w in zip(xs[1:], ("sole of a shoe", "window of an oven", "spring in a pen")):
        words(c, x + 0.08, 5.15, rf"\textbf{{{w}}}", pos="right", gap=0)
    table(c, xs, ys, ROWS)
    for r, row in enumerate(ROWS):
        for k, cell in enumerate(row):
            if cell is None:
                rect(c, xs[k] + 0.08, ys[r + 1] + 0.16, xs[k + 1] - 0.35, ys[r] - 0.16, colour=GREY, width=0.9, dash="dashed", fill="#F8FAFC", layer=FILL)
    says(c, 13.35, 0.4, "invented, for the question")
