"""P3, Chapter 1, fig:zer-border-of-a-cup. One cup of tea with three borders."""

from _p3 import HEAT, STOCK, STRUT, page
from _p3_01 import cup

from chb.figlib import FULL, figure

W, H = FULL, 2.35


@figure("p3-01-border-of-a-cup", size=(W, H), kind="drawing",
        alt="The same cup of tea three times. First the dashed border runs around the tea: heat goes from the tea into the cup and into the air, and both arrows cross it. Then around the cup with the "
            "tea: the arrow from the tea to the cup stays inside, and the arrows into the room cross. Then around the whole room: the same arrows cross nothing.")
def borders(c):
    page(c, W, H)
    y, w, h = 1.55, 1.7, 1.7
    for x, name, box in ((2.2, "the tea", (-0.78, 0.06, 0.78, 1.36)), (6.73, "cup and tea", (-1.05, -0.16, 1.62, 1.86)), (11.26, "the room", (-2.05, -0.55, 2.05, 3.05))):
        c.polygon([(x - 2.15, 0.95), (x + 2.15, 0.95), (x + 2.15, 4.75), (x - 2.15, 4.75)], color="light", width=0.6)
        cup(c, x, y, w, h, liquid="#B7791F", level=0.75)
        c.rounded_rect(x + box[0], y + box[1], x + box[2], y + box[3], 0.15, color=STOCK, width=1.8, dash="dashed")
        c.arrow((x - 0.35, y + 0.75), (x - 1.0, y + 0.75), color=HEAT, width=1.5)
        c.arrow((x + 0.1, y + 1.0), (x + 0.1, y + 2.3), color=HEAT, width=1.5)
        c.arrow((x + 1.05, y + 0.35), (x + 1.95, y + 0.35), color=HEAT, width=1.5)
        c.text((x, 0.45), STRUT + name)
        n = {"the tea": 2, "cup and tea": 2, "the room": 0}[name]
        c.text((x, 5.2), STRUT + ("nothing crosses" if n == 0 else "tea to cup, tea to air" if name == "the tea" else "cup to room, tea to air"), color=HEAT if n else "mutedtext")
