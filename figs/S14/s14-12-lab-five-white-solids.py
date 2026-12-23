"""S14, Chapter 12, fig:des-lab-five-white-solids. The sheet of the lab from above: five columns and three rows."""

from _s14_12 import PAPER, page

from chb.figlib import FULL, figure


@figure("s14-12-lab-five-white-solids", size=(FULL, 2.45), kind="apparatus",
        alt="A sheet of paper from above with five numbered columns and three rows. In the upper row stand five cups with dry white solids, in the middle row five cups with water, in the "
            "lower row five small cups with oil. The words lab, not food stand at the edge of the sheet.")
def sheet(c):
    page(c, FULL, 2.45)
    c.rounded_rect(0.1, 0.1, 13.36, 6.1, 0.08, color="ink", width=0.9, fill=PAPER)
    c.text((1.45, 5.7), r"\strut lab, not food", pos="center", size="footnotesize", color="#BE123C")
    for j, (word, r, fill, colour) in enumerate((("dry solid", 0.6, "white", "#6B7280"), ("in water", 0.72, "#DCEBF7", "#4B7FA8"), ("in oil", 0.52, "#FBEFC4", "#A8842B"))):
        y = 4.6 - 1.65 * j
        c.text((1.45, y), r"\strut " + word, pos="center")
        for k in range(5):
            x = 3.75 + 2.1 * k
            c.circle((x, y), r, color=colour, fill="white", width=1.2)
            c.circle((x, y), r - 0.1, color=colour, fill=fill, width=0.5)
            if j == 0:
                c.circle((x, y), 0.3, color="#9CA3AF", fill="#F3F4F6", width=0.5)
    for k in range(5):
        c.text((3.75 + 2.1 * k, 5.7), str(k + 1), pos="center")
        c.segment((2.7 + 2.1 * k, 0.1), (2.7 + 2.1 * k, 6.1), color="muted", width=0.5)
