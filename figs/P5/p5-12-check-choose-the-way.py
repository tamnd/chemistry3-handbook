"""P5, Chapter 12, fig:ftr-check-way. Four questions and five ways, with empty boxes."""

from _p5_10 import FULL, GREY, figure, page, rect, table

H = 2.6
ROWS = (["Where is the top of a band", "of a liquid, 15 cm⁻¹ wide?"], ["Does carbon monoxide show", "its teeth, 3.8 cm⁻¹ apart?"],
        ["Has each line of hydrogen", "chloride a twin, 2.17 cm⁻¹ apart?"], ["How wide is a line of a gas,", "about 0.15 cm⁻¹?"])


@figure("p5-12-check-choose-the-way", size=(FULL, H), kind="drawing",
        alt="A table with four questions as rows and five differences of the ways as columns: 0.02, 0.25, 0.5, 1 and 16 centimetres. All boxes are empty.")
def draw(c):
    page(c, FULL, H)
    top, widths = H * 2.54 - 0.15, (5.6,) + (1.45,) * 5
    mids = table(c, 0.3, top, widths, [["question", "0.02 cm", "0.25 cm", "0.5 cm", "1 cm", "16 cm"], *[[r, *[""] * 5] for r in ROWS]], h=[0.75] + [1.3] * 4, align="lccccc")
    for y in mids[1:]:
        for k in range(5):
            x = 0.3 + 5.6 + 1.45 * (k + 0.5)
            rect(c, x - 0.22, y - 0.22, x + 0.22, y + 0.22, GREY, "white", 1.0)
