"""F7, Chapter 4, fig:mtb-opening. A mattress in its bed, in its four positions, from above."""

from _f7 import page
from _f7_04 import DARK, ROLL, mattress, square

from chb.figlib import FULL, figure


@figure("f7-04-opening-mattress", size=(FULL, 1.35), kind="drawing",
        alt="Four beds from above, each with a thick head board on the right and a mattress. The red mark is at the upper right, as a filled dot; at the lower right, as an open ring; at the upper left, as an open ring; and at the lower left, as a filled dot. Open rings are on the darker, lower side.")
def beds(c):
    page(c, FULL, 1.35)
    words = {"E": "as you found it", "X": "rolled over", "Y": "head to foot, over", "Z": "turned round, flat"}
    for k, name in enumerate(("E", "X", "Y", "Z")):
        x, y = 1.6 + 3.36 * k, 2.05
        square(c, (x - 1.36, y - 0.74), (x + 1.36, y + 0.74), color="muted", width=0.8)
        c.segment((x + 1.45, y - 0.86), (x + 1.45, y + 0.86), color=DARK, width=3.4)
        turned, over = ROLL[name]
        mattress(c, (x, y), turned, over)
        c.text((x, 0.75), words[name], size="small", tick=True)
