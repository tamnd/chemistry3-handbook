"""F3, Chapter 5, fig:bud-human-error-opened. The box with the words "human error", and what lies in it."""

from math import pi

from _f3_05 import LATER, MEAN, READ

from chb.figlib import FULL, figure, tint

BUBBLE = pi / 6 * 0.5 ** 3                             # mL, a ball of 5 mm
assert f"{BUBBLE:.3f} {100 * BUBBLE / 10:.1f}" == "0.065 0.7"
THINGS = (("half a mark off", r"1\%", "up or down", READ), ("bubble of 5 mm", r"0.7\%", "always too little", READ),
          ("drop left at the tip", r"0.5\%", "always too little", READ), ("one fill forgotten", r"20\%", "a mistake: do it again", MEAN))


@figure("f3-05-human-error-opened", size=(FULL * 0.95, 2.1), kind="drawing",
        alt="An open box with the words human error on its front. Four lines come out of it. Half a mark off: 1 percent, up or "
            "down. Bubble of 5 millimetres: 0.7 percent, always too little. Drop left at the tip: 0.5 percent, always too little. One fill "
            "forgotten: 20 percent, a mistake, do it again.")
def human_error_opened(c):
    dy = 1.0
    c.polygon([(0, dy), (4.6, dy), (4.6, dy + 2.6), (0, dy + 2.6)], width=1.2, fill=tint(LATER, 0.8))
    c.path([(0, dy + 2.6), (-0.9, dy + 3.7)], width=1.2)
    c.path([(4.6, dy + 2.6), (5.3, dy + 3.8)], width=1.2)
    c.text((2.3, dy + 1.3), "human error")
    c.text((7.4, 5.2), "what it is", pos="right", gap=0, color="muted")
    c.text((14.0, 5.2), "how large", pos="right", gap=0, color="muted")
    c.text((18.6, 5.2), "which way", pos="right", gap=0, color="muted")
    c.segment((7.3, 4.75), (26.6, 4.75), color="muted", width=0.6)
    for i, (name, size, way, colour) in enumerate(THINGS):
        y = 4.1 - 1.2 * i
        c.path([(4.6, dy + 1.3), (7.1, y)], color=colour, width=0.8)
        for x, words in ((7.4, name), (14.0, size), (18.6, way)):
            c.text((x, y), words, pos="right", gap=0, color=colour)
