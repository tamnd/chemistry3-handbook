"""O2, Chapter 10, fig:dir-speed-and-place. For four guests: how fast, and where."""

from _o2 import page
from _o2_10 import CENTRE, OUT, Ring, block, heading, say, tint

from chb.figlib import FULL, figure

H = 3.5
ROWS = (("CH3", True, "150 times faster", (2, 4, 6)), ("OCH3", True, r"56\,000 times faster", (2, 4, 6)), ("CO2CH3", False, "slower", (3, 5)), ("Cl", False, "26 times slower", (2, 4, 6)))


@figure("o2-10-speed-and-place", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four rows with a ring, an arrow for the speed and a ring with coloured places. CH3: faster, ortho and para. OCH3: much faster, ortho and para. CO2CH3: slower, meta. Cl: slower, and yet ortho and para; this row is framed.")
def table(c):
    page(c, FULL, H)
    for x, words in ((1.3, "the guest"), (5.4, "how fast?"), (10.2, "where?")):
        heading(c, x, 8.55, words)
    for k, (guest, fast, words, places) in enumerate(ROWS):
        y = 7.1 - 2.02 * k
        if guest == "Cl":
            c.rounded_rect(0.1, y - 0.98, 13.3, y + 1.0, 0.15, color=OUT, width=1.3, fill=tint(OUT, 0.93), layer=0)
        elif k:
            c.segment((0.1, y + 1.0), (13.3, y + 1.0), color="light", width=0.7)
        r = Ring(c, 1.1, y - 0.22, 0.47)
        r.guest(1, guest, CENTRE if fast else OUT)
        colour = CENTRE if fast else OUT
        block(c, (3.6, y - (0.45 if fast else -0.45)), (3.6, y + (0.45 if fast else -0.45)), 0.22, colour)
        say(c, 4.1, y, words, pos="right")
        r = Ring(c, 9.2, y - 0.1, 0.47)
        c.segment(r[1], r.out(1, 0.6), color="ink", width=0.9)
        for n in places:
            c.circle(r.out(n, 0.32), 0.15, color="ink", width=0.7, fill=CENTRE if len(places) == 3 else OUT)
        say(c, 10.5, y, r"\textit{ortho}, \textit{para}" if len(places) == 3 else r"\textit{meta}", pos="right")
