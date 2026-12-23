"""O2, Chapter 10, fig:dir-nine. Nine drawings for toluene: three places of the newcomer, three drawings for each."""

from _o2 import page
from _o2_10 import CENTRE, arenium, ion, panel, same, say, tint

from chb.figlib import FULL, figure

H = 3.55
B = 0.55


@figure("o2-10-three-drawings-three-places", size=(FULL, H), aspect="auto", kind="structure",
        alt="Nine drawings of toluene with a newcomer E, in three rows of three. Row ortho: the plus is on the carbon atom under CH3 in one of the three, which is framed. Row meta: it is under CH3 in none. Row para: again in one, which is framed.")
def nine(c):
    page(c, FULL, H)
    for i, (name, place) in enumerate((("ortho", 2), ("meta", 3), ("para", 4))):
        y = 7.35 - 3.0 * i
        say(c, 0.1, y, r"\textit{" + name + "}", pos="right")
        for k in range(3):
            x = 3.2 + 3.95 * k
            if ion(place)[k][0] == 1:
                panel(c, x - 1.35, y - 1.38, x + 1.5, y + 1.4, CENTRE, tint(CENTRE, 0.92), 1.2)
            arenium(c, x, y - 0.12, place, k, "CH3", B, colour=CENTRE)
            if k:
                same(c, x - 1.95, y - 0.12)
