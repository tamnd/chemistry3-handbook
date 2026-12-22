"""P2, Chapter 4, fig:why-opening. One ice cube in a warm room and one in a freezer, at three moments."""

from _p2_04 import cube

from chb.figlib import BACK, FULL, figure, tint

STEP, H = 3.5, 2.5


@figure("p2-04-opening", size=(FULL, 2.7), kind="story",
        alt="Two rows of three pictures. In a room at 25 degrees Celsius an ice cube becomes smaller in a growing puddle, "
            "and at the end there is only water. In a freezer at minus 10 degrees Celsius the same cube is the same at "
            "all three moments.")
def opening(c):
    for row, (words, cold, melts) in enumerate((("room, 25 °C", False, (0.0, 0.55, 1.0)),
                                                ("freezer, −10 °C", True, (0.0, 0.0, 0.0)))):
        y = -row * (H + 0.45)
        c.text((-0.35, y + 0.95), words.split(", ")[0], pos="left")
        c.text((-0.35, y + 0.4), words.split(", ")[1], pos="left")
        for k, melt in enumerate(melts):
            x = k * STEP
            c.path([(x, y - 0.45), (x + 3.2, y - 0.45), (x + 3.2, y + 2.05), (x, y + 2.05)], closed=True, width=0.6,
                   color="muted", fill=tint("#2B6CB0", 0.93) if cold else "white", layer=BACK)
            c.segment((x, y + 0.12), (x + 3.2, y + 0.12), color="muted", width=0.5, layer=BACK)
            cube(c, x + 0.95, y - 0.02, 1.1, melt)
    for k, words in enumerate(("at the start", "later", "later still")):
        c.text((k * STEP + 1.6, 2.4), words, color="muted")
