"""F3, Chapter 4, fig:tru-dummy-globe. The globe with the gas and the dummy globe on the two arms of a balance."""

from _f3_04 import LATER, MEAN, READ

from chb.figlib import WIDE, figure, tint

R = 1.25


@figure("f3-04-dummy-globe", size=(WIDE, 2.6), kind="apparatus",
        alt="A balance with a beam on a post. On the left hangs a glass globe with a tap and gas inside, on the right a closed, empty "
            "globe of the same size. Equal arrows point up beside both globes: the push of the air.")
def dummy_globe(c):
    c.path([(-0.9, 0), (0.9, 0), (0.5, 0.35), (-0.5, 0.35)], closed=True, width=0.9, fill=tint("muted", 0.8))
    c.segment((0, 0.35), (0, 5.9), width=2.4)
    c.segment((-3.6, 5.9), (3.6, 5.9), width=2.0)
    c.polygon([(-0.22, 5.65), (0.22, 5.65), (0, 5.95)], fill="ink", color="ink", width=0.4)
    c.segment((0, 5.95), (0, 6.5), width=0.8)
    for x, colour, name in ((-3.6, READ, "with gas"), (3.6, LATER, "the dummy, empty")):
        y = 2.75
        c.segment((x, 5.9), (x, y + R + 0.75), width=0.7)
        c.path([(x - 0.13, y + R - 0.05), (x + 0.13, y + R - 0.05), (x + 0.13, y + R + 0.75), (x - 0.13, y + R + 0.75)], closed=True,
               width=0.7, fill="white")
        c.circle((x, y), R, width=1.1, fill=tint(READ, 0.8) if x < 0 else "white")
        c.segment((x - 0.32, y + R + 0.36), (x + 0.32, y + R + 0.36), width=2.0)
        c.text((x, y - R - 0.45), name, pos="center", color=colour)
        side = -1 if x < 0 else 1
        c.arrow((x + side * (R + 0.4), y - 0.7), (x + side * (R + 0.4), y + 0.8), color=MEAN, width=1.6)
        c.text((x + side * (R + 0.6), y + 0.05), "air", pos="left" if x < 0 else "right", gap=0, color=MEAN)
