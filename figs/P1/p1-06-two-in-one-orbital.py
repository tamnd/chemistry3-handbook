"""P1, Chapter 6, fig:orb-two-in-one-orbital. What one orbital can hold, as boxes with arrows."""

from _p1_06 import page

from chb.figlib import WIDE, boxes, figure

SIDE = 1.0


@figure("p1-06-two-in-one-orbital", size=(WIDE, 1.15), kind="orbital",
        alt="Five boxes, each for one orbital. The first is empty, the second has one arrow up, the third one arrow up and one "
            "arrow down. The fourth has two arrows up and is crossed out, the fifth has three arrows and is crossed out.")
def two(c):
    page(c, 10.8, 2.9)
    for k, (arrows, words) in enumerate((("", "empty"), ("u", "one electron"), ("ud", "a pair"), ("uu", "never"), ("udu", "never"))):
        x = 1.0 + 2.2 * k
        bad = words == "never"
        c.polygon([(x - SIDE / 2, 1.2), (x + SIDE / 2, 1.2), (x + SIDE / 2, 1.2 + SIDE), (x - SIDE / 2, 1.2 + SIDE)],
                  fill="white", width=1.0)
        boxes.spin(c, x, 1.2 + SIDE / 2, arrows, SIDE)
        if bad:
            c.segment((x - 0.68, 1.02), (x + 0.68, 2.38), color="#B3471B", width=2.0, layer=3)
        c.text((x, 0.5), words, pos="center", gap=0, size="footnotesize", color="#B3471B" if bad else "ink")
