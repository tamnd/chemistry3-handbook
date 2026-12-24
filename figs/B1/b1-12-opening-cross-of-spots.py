"""B1, Chapter 12, fig:dna-opening. The spots of a screw with a turn of 3.4 nm and ten steps, computed, with the numbers of the lines."""

from _b1 import page
from _b1_12 import GREY, HOT, film, level, say
from chb.figlib import FULL, figure

H, S = 3.35, 0.071


@figure("b1-12-opening-cross-of-spots", size=(FULL, H), kind="spectrum",
        alt="A square of film with grey and black spots that make a cross. The spots lie on level lines, numbered 1 to 10 from the middle upward. Lines 1, 2, 3 and 5 have spots that go outward. Line 4 has none. Line 10, near the upper edge, has a strong spot in the middle. The lower half is the mirror image of the upper one.")
def f(c):
    page(c, FULL, H)
    o = (6.73, 4.25)
    film(c, o, S, 0.34, 10)
    x = o[0] + S * 46
    for n in range(1, 11):
        y = o[1] + S * level(n, 3.4)
        ink = HOT if n in (4, 10) else GREY
        c.segment((x, y), (x + 0.15, y), color=ink, width=0.8)
        c.text((x + 0.42, y), str(n), color=ink, gap=0)
    say(c, x + 0.8, o[1] + S * level(10, 3.4), "strong", HOT, "right")
    say(c, x + 0.8, o[1] + S * level(4, 3.4), "empty", HOT, "right")
    say(c, o[0] - S * 46 - 0.25, o[1], "the middle", GREY, "left")
