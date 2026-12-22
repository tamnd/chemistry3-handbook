"""F2, Chapter 3, fig:eha-who-wears-what. What researchers said that they wear, from Schroeder and others (2016)."""

from _f2_03 import GLOVE, GOOD

from chb.figlib import WIDE, figure, tint

SHARES = [("university", 66, 61), ("state", 73, 76), ("industry", 87, 83)]


@figure("f2-03-who-wears-what", size=(WIDE, 2.3), kind="graph", aspect="auto",
        alt="Bars from 0 to 100 percent. University: coat 66, eye protection 61. State: coat 73, eye protection 76. Industry: coat 87, eye protection 83. "
            "The part up to 100 percent is drawn as an open bar.")
def who(c):
    c.number_line(0, 100, 20, arrows="", over=2)
    for i, (place, coat, eyes) in enumerate(SHARES):
        y = 6.1 - 2.2 * i
        c.text((0, y), place, pos="left", gap=5)
        for v, words, colour, dy in ((coat, "coat", GLOVE, 0.45), (eyes, "eye protection", GOOD, -0.45)):
            z = y + dy
            c.path([(v, z - 0.38), (100, z - 0.38), (100, z + 0.38), (v, z + 0.38)], color="muted", width=0.5, dash="dashed")
            c.polygon([(0, z - 0.38), (v, z - 0.38), (v, z + 0.38), (0, z + 0.38)], fill=tint(colour, 0.6), color=colour, width=0.8)
            c.text((v, z), str(v), pos="left", gap=4)
            if i == 0:
                c.text((0, z), words, pos="right", gap=4)
    c.text((50, -0.6), "of 100 who answered", pos="below", gap=3)
