"""E1, Chapter 13, fig:cla-reading-order. Six steps for any pack, from the back to the front."""

from _e1 import page
from _e1_13 import BACK_SIDE, CAN, FRONT, GREY, PLUM, WARN, note
from _e1_ideas import box, link

from chb.figlib import FULL, figure


@figure("e1-13-reading-order", size=(FULL, 2.55), kind="graph",
        alt="A flow chart with six boxes in two rows. 1 what is it, 2 warnings and signs, 3 the date, 4 the list and the line of 1 percent, 5 the front and "
            "its claims, 6 one claim into a question. From the first box an arrow goes to: no label, not used. From the second one to: not for me, back on the shelf.")
def order(c):
    page(c, FULL, 2.55)
    words = ((["1. What is it?", "Has it a label?"], CAN), (["2. Warnings", "and red signs"], WARN), (["3. How long", "does it keep?"], PLUM),
             (["4. The list, and", r"the line at 1\,\%"], BACK_SIDE), (["5. The front:", "which words claim?"], GREY), (["6. One claim", "into a question"], FRONT))
    boxes = []
    for k, (lines, colour) in enumerate(words):
        boxes.append(box(c, 2.0 + 4.73 * (k % 3), 4.25 if k < 3 else 1.0, 3.3, 1.2, lines, colour, strong=True))
    for a, b in ((0, 1), (1, 2), (3, 4), (4, 5)):
        link(c, boxes[a], boxes[b])
    c.path([(11.46, 3.62), (11.46, 2.6), (2.0, 2.6)], color="ink", width=0.9)
    c.arrow((2.0, 2.6), (2.0, 1.65), color="ink", width=0.9)
    for k, t in ((0, "no label: not used"), (1, "not for me: back on the shelf")):
        x = 2.0 + 4.73 * k
        c.arrow((x, 4.9), (x, 5.55), color=WARN, width=0.9, dash="dashed")
        note(c, x, 5.85, t, "center", WARN)
    note(c, 6.73, 2.95, "the back", "center", "mutedtext")
