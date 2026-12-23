"""E1, Chapter 10, fig:glu-paint-can-label. The back of an invented can, with the five lines that are worth looking for."""

from _e1_10 import page, words
from _e1_label import pack

from chb.figlib import FULL, figure

LINES = [("Use from 5 °C on.", "Cold balls do not join."), ("10 L for 100 m², one coat.", "Wet film: 0.10 mm."), ("Air the room well.", "The helpers go into the air."),
         ("Keep away from children.", "In its first can, and closed."), ("Poison centre: number", "Write it on your phone, too.")]


@figure("e1-10-paint-can-label", size=(FULL, 1.75), kind="drawing",
        alt="The label of an invented can with the word example on it. Five lines: use from 5 degrees Celsius on; 10 litres for 100 square metres, one coat; air the room well; keep away "
            "from children; poison centre, with its number. An arrow goes from each line to a short reason: cold balls do not join; wet film of 0.10 mm; the helpers go into the air; in its "
            "first can, and closed; write it on your phone, too.")
def label(c):
    page(c, FULL, 1.75)
    ends = pack(c, 0.2, 0.2, 5.4, 3.95, "Wall paint, white", [a for a, _ in LINES], head="", marks=range(5))
    for (_, b), (_, q) in zip(LINES, ends, strict=True):
        c.arrow((q[0] + 0.1, q[1]), (q[0] + 1.1, q[1]), color="muted", width=0.9)
        words(c, q[0] + 1.3, q[1], b, pos="right")
