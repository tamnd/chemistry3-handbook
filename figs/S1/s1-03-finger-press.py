"""S1, Chapter 3, fig:fee-finger-press. One finger presses on a cushion, on bread and on a board."""

from _s1 import Art, card, page, thing
from _s1_03 import bread, cushion, finger

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-finger-press", size=(FULL, 2.0), kind="drawing",
        alt="Three cards. A finger presses on a cushion of cloth and makes a deep dent. The same finger presses on a loaf of bread and makes a small dent. It presses on a board of wood, and "
            "the board stays flat.")
def finger_press(c):
    page(c, FULL, 2.0)
    for k, w in enumerate(("a cushion", "bread", "a board")):
        x = 0.05 + 4.5 * k
        card(c, x, 0.05, x + 4.36, 5.0, w, fill="#FFF6E3")
        a = Art(c, (x + 2.1, 0.98), 1.22)
        if k == 0:
            cushion(a, 0.75)
        elif k == 1:
            bread(a, 0.32)
        else:
            thing(a.sub(s=1.3), "board", "wood")
        finger(Art(c, (x + 2.1, 0.98 + 1.22 * (0.6, 0.92, 0.62)[k]), (0.8, 0.74, 0.8)[k], turn=17))
