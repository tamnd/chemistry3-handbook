"""S1, Chapter 2, fig:mat-problem-six-things. Problem: say the material of six things."""

from _s1 import card, page, thing
from _s1_02 import can, cup, duck

from chb.figlib import FULL, figure

COLOURS = "real"
THINGS = (("ball", "rubber"), ("glass", "glass"), ("can", "metal"), ("cup", "pottery"), ("stone", "stone"), ("duck", "plastic"))


@figure("s1-02-problem-six-things", size=(FULL, 2.5), kind="drawing",
        alt="Six cards. A green ball with a zigzag. A clear drinking glass. A grey watering can that shines. A cream cup with a blue line. A grey stone with speckles. A red "
            "duck with dots.")
def six_things(c):
    page(c, FULL, 2.5)
    for k, (name, m) in enumerate(THINGS):
        x, y = 0.05 + 4.5 * (k % 3), 3.25 - 3.15 * (k // 3)
        a = card(c, x, y, x + 4.36, y + 3.05, fill="#FFF6E3")
        a = a.sub((0, 0.45 if name in ("ball", "stone", "can", "duck") else 0.1), 1.3 if name in ("stone", "can", "ball", "duck") else 1.45 if name == "glass" else 1.0)
        own = {"can": can, "cup": cup, "duck": duck}
        own[name](a, m) if name in own else thing(a, name, m)
