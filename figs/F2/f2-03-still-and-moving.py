"""F2, Chapter 3, fig:eha-still-and-moving. What is left of 60 minutes, with the shares that Phalen, Le and Wong measured for ethanol (2014)."""

from _f2_03 import GLOVE, LIQUID, STEEL

from chb.figlib import WIDE, figure, tint

LOSS = [("on the device, at rest", 0.0, STEEL), ("latex, moving", 0.23, GLOVE), ("nitrile, moving", 0.31, GLOVE)]
assert [round(60 * (1 - v)) for _, v, _ in LOSS] == [60, 46, 41] and round(1 - 7.8 / 11.3, 2) == 0.31


@figure("f2-03-still-and-moving", size=(WIDE, 1.75), kind="graph", aspect="auto",
        alt="Three bars on a line of minutes from 0 to 60. On the test device at rest 60 minutes. A moving latex glove 46 minutes and a moving nitrile glove 41 minutes. "
            "The part that is lost is drawn as an open bar.")
def moving(c):
    c.number_line(0, 60, 10, arrows="", over=2)
    for i, (words, loss, colour) in enumerate(LOSS):
        y = 3.3 - 1.2 * i
        t = 60 * (1 - loss)
        c.polygon([(0, y - 0.38), (t, y - 0.38), (t, y + 0.38), (0, y + 0.38)], fill=tint(colour, 0.55), color=colour, width=0.8)
        if loss:
            c.path([(t, y - 0.38), (60, y - 0.38), (60, y + 0.38), (t, y + 0.38)], color=LIQUID, width=0.8, dash="dashed")
        c.text((0, y), words, pos="left", gap=4)
        c.text((t, y), f"{round(t)} min", pos="left", gap=4)
    c.text((30, -0.35), "breakthrough time in minutes", pos="below", gap=3)
