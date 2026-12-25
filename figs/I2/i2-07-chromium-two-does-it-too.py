"""I2, Chapter 7, fig:hmp-also. Six ions with six neighbours: the electrons on the upper shelf, and the measured distances."""

from _i2_07 import AIMS, WRONG, boxes, page, say, table
from chb.figlib import FULL, figure


@figure("i2-07-chromium-two-does-it-too", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A table of six ions with their electrons on the two upper places and the distances in a crystal. Chromium(III) 0 electrons: six at 199.3. Chromium(II) 1: 197.8, 201.2, far 242.7. Manganese(III) 1: four at 193.2, two at 228.4. "
            "Manganese(II) 2, one in each: 210.4 and 213.1. Nickel(II) 2: 198.1 and 202.1. Copper(II) 3: 190.7, 193.0, far 230.5 pm.")
def chromium_two(c):
    page(c, FULL, 3.1)
    rows = (("chromium(III)", ("", ""), "six at 199.3", "oxide", 0), ("chromium(II)", ("u", ""), "four near 200", "fluoride", "two at 242.7"), ("manganese(III)", ("u", ""), "four at 193.2", "oxide", "two at 228.4"),
            ("manganese(II)", ("u", "u"), "six, 210 to 213", "fluoride", 0), ("nickel(II)", ("u", "u"), "six, 198 to 202", "fluoride", 0), ("copper(II)", ("ud", "u"), "four near 192", "fluoride", "two at 230.5"))
    step = 0.98
    low = table(c, (0.2, 4.1, 5.7, 7.8, 10.6), 7.4, ("ion", "upper two", "in the", "near, pm", "far, pm"), [[""] * 5] * 6, step=step, left=(0, 2, 3, 4))
    for k, (ion, held, near_, solid, far) in enumerate(rows):
        y = low + step * (5.5 - k)
        say(c, 0.2, y, ion, pos="right", bold=bool(far))
        for j, arrows in enumerate(held):
            x = 3.72 + 0.62 * j
            c.rounded_rect(x, y - 0.31, x + 0.62, y + 0.31, 0.02, color=AIMS, width=1.2, fill="white")
            if arrows:
                boxes.spin(c, x + 0.31, y, arrows, height=0.44)
        say(c, 5.7, y, solid, pos="right")
        say(c, 7.8, y, near_, pos="right")
        say(c, 10.6, y, far or "none", pos="right", bold=bool(far), hue=WRONG if far else "muted")
