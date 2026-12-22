"""F2, Chapter 4, fig:wei-bubble. An air bubble of 0.30 mL in the tip of a burette, and what it does to the reading."""

from _f2_04 import PUSH, WATER
from _f2_04_burette import held, lower_end

from chb.figlib import FULL, figure

BUBBLE = (1.5, 19.97)
assert abs(held(*BUBBLE) - 0.30) < 0.001


@figure("f2-04-bubble-in-the-tip", size=(FULL, 3.1), panels=3, kind="apparatus",
        alt="The lower end of a burette, three times. A: a bubble of air sits in the tip under the tap, and the reading is 0.40. B: the tap is open and "
            "the bubble leaves through the tip. C: the tip is full of liquid. The level has gone down to 0.70, but the glass below is still empty.")
def bubble_in_the_tip(a, b, d):
    for c, words, cap in ((a, "0.40", "air in the tip"), (b, "", "the bubble leaves"), (d, "0.70", "0.30 mL that never arrived")):
        c.view(-21, 25, -15, 53)
        c.caption = cap
        if words:
            c.text((0, 50), f"reading {words} mL", color=PUSH if c is d else "ink", gap=0)
        c.path([(-13, -6), (-13, -14.5), (13, -14.5), (13, -6)], width=1.0)
    lower_end(a, 0, 0, bubble=BUBBLE)
    lower_end(b, 0, 0, bubble=(0, 9), opened=True)
    b.circle((0, -4.4), 2.3, fill="white", width=0.7)
    b.path([(5.5, 9), (5.5, -5)], color=WATER, width=1.1, arrow="->")
    lower_end(d, 0, 0)
    for c, words, colour in ((a, "air", PUSH), (d, "liquid", WATER)):
        c.path([(12, 12), (3.0, 12)], color=colour, width=1.0, arrow="->")
        c.text((12.2, 12), words, pos="right", color=colour, gap=2)
    d.text((0, -10.4), "still empty", gap=0, color="muted")
