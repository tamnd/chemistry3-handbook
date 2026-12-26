"""B1, Chapter 9, fig:inh-three-kinds. A brake on the same seat, on another seat, and with a bond."""

from _b1 import page
from _b1_08 import letter, say
from _b1_09 import rod, seats, wedge
from chb.figlib import FULL, figure


def both(c, x, y, dx=0.75):
    """Two arrows, there and back."""
    c.arrow((x - dx / 2, y + 0.1), (x + dx / 2, y + 0.1), color="muted", width=1.2)
    c.arrow((x + dx / 2, y - 0.1), (x - dx / 2, y - 0.1), color="muted", width=1.2)


@figure("b1-09-field-three-brakes", size=(FULL, 2.35), kind="drawing",
        alt="Three panels. a, an orange rod goes into the pocket of a round enzyme and out again, and a violet substrate waits outside. b, an orange wedge goes into a notch at the back and out again, while the substrate sits in the pocket. "
            "c, an orange rod is tied to the pocket by a black line, and the arrow goes one way only.")
def draw(c):
    page(c, FULL, 2.35)
    r, y = 0.78, 3.55
    for k in range(3):
        x = 0.15 + 4.5 * k
        letter(c, x, 5.6, "abc"[k])
        if k:
            c.segment((x - 0.12, 0.35), (x - 0.12, 5.75), color="light", width=0.8)
        one, two = x + 1.0, x + 3.25
        back = None if k != 1 else False
        kind = "S" if k == 1 else None
        seats(c, one, y, r, 90, kind, back)
        if k == 0:
            rod(c, one + 0.55, y + 1.45, r, "I", 60)
            seats(c, two, y, r, 90, "I")
            rod(c, two - 0.1, y + 1.55, r, "S", 80)
            both(c, (one + two) / 2, y)
        if k == 1:
            wedge(c, one + 0.55, y - 1.0, r, 70)
            seats(c, two, y, r, 90, "S", True)
            both(c, (one + two) / 2, y)
        if k == 2:
            rod(c, one + 0.55, y + 1.45, r, "I", 60)
            seats(c, two, y, r, 90, "I")
            c.segment((two, y - 0.05), (two, y - 0.36), color="ink", width=3.0)
            c.arrow(((one + two) / 2 - 0.4, y), ((one + two) / 2 + 0.4, y), color="ink", width=1.4)
        for n, words in enumerate((("in the pocket,", "comes and goes"), ("in another place,", "comes and goes"), ("with a bond,", "stays"))[k]):
            say(c, (x + 2.1, 1.1 - 0.45 * n), words, "center", "ink")
