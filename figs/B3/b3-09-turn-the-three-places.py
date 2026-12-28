"""B3, Chapter 9, fig:rbs-turn. The three transfer RNAs and the message of the entry 4Y4P from the front and from above. The moving figure is interactive/turn-the-three-places."""

from _b3 import RNA, page
from _b3_01 import words
from _b3_07_space import turned
from _b3_09 import INKS, PLACES, copy_xy, paint, ribbon
from chb.figlib import FULL, figure


def band_of(part):
    return [p for (_, atom), p in sorted(PLACES[part].items()) if atom == "P"]


@figure("b3-09-turn-the-three-places", size=(FULL, 2.9), aspect="auto", kind="molecule-3d",
        alt="Three bands in the form of an L and a short band below them, twice. From the front the three stand side by side on the message, and the upper ends of the two at the right touch. From the side the three lie behind each other as an upright stack.")
def turn_places(c):
    page(c, FULL, 2.9)
    s = 0.055
    for x, turn, t in ((5.3, 0, "from the front"), (10.6, 90, "after a quarter turn")):
        y, parts = 1.7, []
        for part, ink in (*INKS.items(), ("message", RNA)):
            ribbon(c, [turned(p, turn, 0) for p in band_of(part)], x, y, s, ink, 3.8, parts=parts)
        paint(c, parts, x, y, s)
        for part in "EPA":
            q = copy_xy(turned(PLACES[part][76, "O3'"], turn, 0), x, y, s)
            c.circle(q, 0.17, fill="#FBBF24", color="#78350F", width=0.9)
        words(c, 0.3 if turn == 0 else 8.6, 7.0, t, "right")
        if turn == 0:
            for part in "EPA":
                q = copy_xy(PLACES[part][35, "C1'"], x, y, s)
                words(c, q[0], 0.8, part, colour=INKS[part])
    c.segment((0.4, 0.45), (0.4 + 10 * s, 0.45), width=1.2)
    words(c, 0.4 + 5 * s, 0.75, "1 nm")
